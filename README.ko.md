# Xytron Vision

[English](README.md) · 한국어

Windows에서 노트북 내장 카메라 또는 USB 웹캠으로 YOLO 객체 검출, 차선 분할, Canny 에지 검출을 실행할 수 있습니다. 필요하면 호환되는 카메라 퍼블리셔의 영상을 처리하는 ROS 2 Humble 노드 두 개도 사용할 수 있습니다. Windows 미리보기와 ROS 2 노드는 각각 독립적으로 실행됩니다.

**처음 실행하는 순서** · [카메라 없이 테스트](#카메라-없이-테스트하기) → [웹캠 사용](#웹캠-사용하기) · [ROS 2 영상 연결](#ros-2-humble)

> 웹캠과 ROS 도구를 실행하려면 Git으로 저장소를 복제하세요. ZIP에는 안내 문서와 샘플 이미지가 들어 있습니다.

## 카메라 없이 테스트하기

1. Windows에 `py` 런처가 포함된 64비트 Python을 설치하고 복제한 프로젝트 폴더를 엽니다.
2. `SETUP_WINDOWS.cmd`를 더블클릭해 로컬 가상 환경에 필요한 패키지를 설치합니다. 이 단계에는 인터넷 연결이 필요합니다.
3. `TEST_WITHOUT_CAMERA.cmd`를 실행합니다. `test_results` 폴더에서 저장소에 포함된 샘플 이미지로 만든 PNG 미리보기 4개를 확인할 수 있습니다.

샘플 이미지의 용도는 영상 처리 과정이 정상적으로 동작하는지 확인하는 것입니다. 차선 검출 정확도를 평가하려면 별도의 검증 데이터가 필요합니다.

### 샘플 출력

카메라 없이 테스트하면 [입력 이미지](road_test.jpg)에서 `combined.png`, `objects.png`, `lanes.png`, `canny.png`가 생성됩니다. 아래 Canny 미리보기는 같은 이미지에 Windows 미리보기와 동일한 임계값 80과 160을 적용한 결과입니다.

<img src="docs/results/sample-canny.png" width="330" alt="샘플 이미지의 버스와 보행자 윤곽을 표시한 Canny 에지 미리보기">

## 웹캠 사용하기

내장 카메라는 [LAPTOP](LAPTOP), USB 웹캠은 [EXTERNAL_WEBCAM](EXTERNAL_WEBCAM) 폴더를 엽니다. 실행 파일은 한 번에 하나씩 더블클릭합니다. 종료하려면 미리보기 창에서 **Q** 또는 **Esc**를 누릅니다.

| 실행 파일 | 미리보기 |
| --- | --- |
| `LANE_AND_OBJECTS.cmd` | 차선 오버레이와 도로 관련 객체 |
| `OBJECT_ONLY.cmd` | YOLO11n의 전체 객체 클래스 |
| `LANE_ONLY.cmd` | 차선 분할 |
| `CANNY_ONLY.cmd` | 임계값 80과 160을 적용한 에지 검출 |
| `CANNY_CLASSIC.cmd` | 가우시안 블러와 임계값 50, 150을 적용한 에지 검출. **Space**를 누르면 원본 영상 표시를 전환할 수 있습니다. |

Windows에 등록된 카메라 이름을 보려면 `LIST_CAMERAS.cmd`를 실행합니다. 외장 카메라용 실행 파일은 Logitech BRIO를 우선 선택합니다. 이름만으로 구분하기 어려우면 목록에서 장치를 선택합니다. 미리보기를 시작하기 전에 웹캠을 사용하는 다른 앱을 닫습니다.

## ROS 2 Humble

카메라 퍼블리셔 또는 Gazebo 이미지 브리지를 먼저 실행합니다. Ubuntu 22.04에서 [ros2](ros2) 폴더로 이동해 `bash run_ros.sh objects` 또는 `bash run_ros.sh canny`를 실행합니다. Windows에서 Ubuntu-22.04 WSL 배포판을 사용하는 경우 같은 폴더의 해당 `.cmd` 파일을 실행할 수 있습니다.

| 입력 토픽 | 노드 | 출력 |
| --- | --- | --- |
| `/camera/image_raw` | `object_detection_node.py` | `/camera/detections`에 검출 결과를 표시한 이미지 |
| `/camera/image_raw` | `camera_node.py` | `/camera/edges`에 회색조 에지 이미지 |

두 노드는 원본 이미지 헤더를 유지하며 영상 처리 결과만 발행합니다. ROS 의존성, 출력 확인 방법, 카메라 옵션은 [설치 및 문제 해결 안내(영어)](README.txt)를 참고하세요.

## 모델과 샘플 이미지

- [YOLO11n](models/yolo11n.pt)은 신뢰도 임계값 0.45로 객체를 검출합니다.
- [차선 분할 모델](models/lane_best_150.pt)은 이 프로젝트에서 학습한 모델이며 신뢰도 임계값은 0.25입니다.
- [road_test.jpg](road_test.jpg)는 Ultralytics의 샘플 이미지 `bus.jpg`입니다.

공개된 모델 파일은 학습 환경의 로컬 경로를 제거한 버전입니다. 두 체크포인트에는 Ultralytics AGPL-3.0 메타데이터가 포함되어 있습니다. 자세한 내용은 [Ultralytics 라이선스](https://ultralytics.com/license)를 참고하세요.

## 문제 해결

| 증상 | 확인할 항목 |
| --- | --- |
| Windows 미리보기에서 카메라를 열 수 없음 | 카메라를 사용하는 다른 앱을 닫고 `LIST_CAMERAS.cmd`에서 연결하려는 장치를 확인합니다. |
| 실행 시 Python 패키지가 없다고 표시됨 | `SETUP_WINDOWS.cmd`를 실행한 뒤 같은 폴더에서 다시 시도합니다. |
| ROS 노드가 영상을 받지 못함 | 카메라 퍼블리셔 또는 Gazebo 브리지를 실행하고 `ros2 topic hz /camera/image_raw`로 영상이 들어오는지 확인합니다. |

## 프로젝트 파일

| 경로 | 역할 |
| --- | --- |
| [live_detection.py](live_detection.py) | Windows 웹캠 미리보기와 카메라 없는 이미지 테스트 |
| [camera_sources.py](camera_sources.py) | 카메라 검색과 장치 선택 |
| [LAPTOP](LAPTOP), [EXTERNAL_WEBCAM](EXTERNAL_WEBCAM) | 내장 카메라와 USB 웹캠용 Windows 실행 파일 |
| [ros2](ros2) | 기존 ROS 2 영상을 처리하는 노드와 실행 파일 |
| [models](models), [road_test.jpg](road_test.jpg) | 모델 체크포인트와 오프라인 테스트 이미지 |

관련 프로젝트 · [x500_live 한국어 README](https://github.com/n00bly12-crypto/x500_live/blob/main/README.ko.md)
