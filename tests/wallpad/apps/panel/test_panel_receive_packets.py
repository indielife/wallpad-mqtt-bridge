"""Panel.receive_packets 단위 테스트."""

import asyncio
from unittest.mock import AsyncMock, MagicMock

import pytest

from wallpad.apps.panel.panel import Panel
from wallpad.protocol.kocom.parser import KocomPacketParser

# sum(bytes[:17])=1016, v_sum=0, checksum=(1016+1+0)%256=0xf9
VALID_PACKET = "aa5530bc000e00010000ffff000000000000f90d0d"
INVALID_CHECKSUM = "aa5530bc000e00010000ffff000000000000ff0d0d"


def _byte_seq(hex_str: str, stop: BaseException | None = None) -> list[bytes | BaseException]:
    seq: list[bytes | BaseException] = [
        bytes.fromhex(hex_str[i : i + 2]) for i in range(0, len(hex_str), 2)
    ]
    if stop is not None:
        seq.append(stop)
    return seq


@pytest.fixture
def panel():
    p = Panel.__new__(Panel)
    p.name = "kocom"
    p.transport = AsyncMock()
    p.process_packet = MagicMock()
    cfg = MagicMock()
    p.parser = KocomPacketParser(cfg)
    return p


async def test_valid_packet_dispatched(panel):
    """유효 패킷 수신 시 process_packet이 정확히 한 번 호출된다."""
    panel.transport.read.side_effect = _byte_seq(VALID_PACKET, asyncio.CancelledError())

    with pytest.raises(asyncio.CancelledError):
        await panel.receive_packets()

    panel.process_packet.assert_called_once_with(VALID_PACKET)


async def test_garbage_before_start_byte_ignored(panel):
    """시작 바이트 이전 쓰레기 데이터는 무시하고 유효 패킷만 dispatch한다."""
    garbage = "b1b2b3"
    panel.transport.read.side_effect = _byte_seq(garbage + VALID_PACKET, asyncio.CancelledError())

    with pytest.raises(asyncio.CancelledError):
        await panel.receive_packets()

    panel.process_packet.assert_called_once_with(VALID_PACKET)


async def test_invalid_checksum_not_dispatched(panel):
    """체크섬이 불일치하는 패킷은 process_packet이 호출되지 않는다."""
    panel.transport.read.side_effect = _byte_seq(INVALID_CHECKSUM, asyncio.CancelledError())

    with pytest.raises(asyncio.CancelledError):
        await panel.receive_packets()

    panel.process_packet.assert_not_called()


async def test_two_valid_packets_dispatched(panel):
    """연속된 두 유효 패킷이 각각 한 번씩 dispatch된다."""
    panel.transport.read.side_effect = _byte_seq(VALID_PACKET * 2, asyncio.CancelledError())

    with pytest.raises(asyncio.CancelledError):
        await panel.receive_packets()

    assert panel.process_packet.call_count == 2


async def test_sof_byte_in_payload_does_not_break_frame(panel):
    """패킷 페이로드 내부에 SOF의 첫 바이트가 나타나도 프레임이 깨지지 않는다."""
    valid_packet_with_aa = "aa5530bc000e00010000aa00000000000000a50d0d"
    panel.transport.read.side_effect = _byte_seq(valid_packet_with_aa, asyncio.CancelledError())

    with pytest.raises(asyncio.CancelledError):
        await panel.receive_packets()

    panel.process_packet.assert_called_once_with(valid_packet_with_aa)


async def test_corrupt_frame_and_garbage_are_diagnosed_then_recover(panel, caplog):
    """폐기 원본과 이유를 남기면서 뒤따르는 정상 프레임을 복구한다."""
    caplog.set_level("DEBUG")
    panel.transport.read.side_effect = _byte_seq(
        "b1b2" + INVALID_CHECKSUM + VALID_PACKET, asyncio.CancelledError()
    )

    with pytest.raises(asyncio.CancelledError):
        await panel.receive_packets()

    panel.process_packet.assert_called_once_with(VALID_PACKET)
    assert "reason=checksum" in caplog.text
    assert INVALID_CHECKSUM in caplog.text
    assert "reason=resync" in caplog.text
    assert "b1b2" in caplog.text
    assert f"event=rx_frame raw={VALID_PACKET}" in caplog.text


async def test_partial_frame_is_recorded_on_reader_shutdown(panel, caplog):
    caplog.set_level("DEBUG")
    panel.transport.read.side_effect = _byte_seq(VALID_PACKET[:12], asyncio.CancelledError())

    with pytest.raises(asyncio.CancelledError):
        await panel.receive_packets()

    assert "reason=incomplete" in caplog.text
    assert VALID_PACKET[:12] in caplog.text


async def test_long_noise_is_logged_in_bounded_groups(panel, caplog):
    caplog.set_level("DEBUG")
    panel.transport.read.side_effect = _byte_seq(
        "b1" * 200 + VALID_PACKET, asyncio.CancelledError()
    )

    with pytest.raises(asyncio.CancelledError):
        await panel.receive_packets()

    records = [r.message for r in caplog.records if "reason=resync" in r.message]
    assert 1 < len(records) <= 5
    assert all(len(r.split("raw=")[1]) <= 128 for r in records)


async def test_damaged_tail_is_discarded_before_normal_frame(panel, caplog):
    caplog.set_level("DEBUG")
    bad_tail = VALID_PACKET[:-2] + "00"
    panel.transport.read.side_effect = _byte_seq(bad_tail + VALID_PACKET, asyncio.CancelledError())
    with pytest.raises(asyncio.CancelledError):
        await panel.receive_packets()
    panel.process_packet.assert_called_once_with(VALID_PACKET)
    assert "reason=tail" in caplog.text
