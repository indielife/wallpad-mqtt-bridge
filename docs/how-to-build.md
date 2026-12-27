# Local build and test guide

## Prerequisites

- Docker 설치
- 월패드가 EW11 등 시리얼-네트워크 변환기를 통해 네트워크에 연결되어 있을 것 (Socket 모드)
- MQTT 브로커 접근 가능 (HA VM 내의 Mosquitto를 그대로 사용 가능)

## Image build

```bash
docker build -t wallpad-mqtt-bridge .
```

> 이 문서는 **실제 구동**에 초점을 둡니다.
> 이미지 빌드 후 컨테이너 내부 파일 구조를 검증하는 방법은
> [development.md](development.md#docker-build-and-image-inspection)를 참조하세요.

## Configuration file

`scripts/options.example.json`을 복사해 실제 환경에 맞게 수정합니다.

```bash
cp scripts/options.example.json scripts/options.json
```

`scripts/options.json`에서 수정할 항목:

| 항목 | 위치 | 예시 |
|------|------|------|
| MQTT 브로커 IP | `MQTT Broker.Server` | `192.168.0.10` |
| MQTT 계정 | `MQTT Broker.Username / Password` | HA에서 설정한 값 |
| EW11 IP | `Wallpad.Socket.Server` | `192.168.0.11` |
| EW11 포트 | `Wallpad.Socket.Port` | `8899` |
| 활성화할 기기 | `Wallpad.Enabled Devices` | 필요한 항목만 `true` |

> `scripts/options.json`은 `.gitignore`에 추가해 실제 IP/비밀번호가 커밋되지 않도록 합니다.

## Running the container (socket mode)

```bash
docker run --rm -it \
  -v "$(pwd)/scripts/options.json":/data/options.json \
  wallpad-mqtt-bridge
```

로그 레벨을 `debug`로 설정하면 RS485 패킷 수신 내용을 실시간으로 확인할 수 있습니다.

## Inspecting through a shell

```bash
docker run --rm -it \
  -v "$(pwd)/scripts/options.json":/data/options.json \
  wallpad-mqtt-bridge bash
```

## Note: serial mode

USB 시리얼 젠더를 직접 우분투 호스트에 연결한 경우 `--device` 옵션으로 전달할 수 있습니다.
단, HA VM이 해당 USB 포트를 점유하고 있으면 동시에 사용할 수 없습니다.

```bash
docker run --rm -it \
  --device=/dev/ttyUSB0:/dev/ttyUSB0 \
  -v "$(pwd)/scripts/options.json":/data/options.json \
  wallpad-mqtt-bridge
```
