# Xytron Vision

English · [한국어](README.ko.md)

Run YOLO object detection, lane segmentation, or Canny edge detection with a built-in laptop camera or USB webcam on Windows. Two optional ROS 2 Humble nodes process images from any compatible camera publisher. The Windows preview and ROS nodes run independently.

**Start here** · [Test without a camera](#try-it-without-a-camera) → [Use a webcam](#use-a-webcam) · [Connect a ROS 2 image publisher](#ros-2-humble)

> Use a Git checkout to run the webcam and ROS tools. The ZIP includes the guides and sample images.

## Try it without a camera

1. Install 64-bit Python with the Windows `py` launcher. Open the project folder in your Git checkout.
2. Double-click `SETUP_WINDOWS.cmd` to install dependencies in a local virtual environment. This step requires an internet connection.
3. Run `TEST_WITHOUT_CAMERA.cmd`. Open `test_results` to see four PNG previews from the included sample image.

The sample exercises the processing pipeline. It does not measure lane detection accuracy.

### Sample output

The offline test creates `combined.png`, `objects.png`, `lanes.png`, and `canny.png` from the included [input image](road_test.jpg). This saved Canny preview uses the same image and the Windows preview thresholds of 80 and 160.

<img src="docs/results/sample-canny.png" width="330" alt="Canny edge preview showing the outlines of a bus and pedestrians from the sample image">

## Use a webcam

Open [LAPTOP](LAPTOP) for the built-in camera or [EXTERNAL_WEBCAM](EXTERNAL_WEBCAM) for a USB webcam. Double-click one launcher at a time. Press **Q** or **Esc** in the preview to exit.

| Launcher | Preview |
| --- | --- |
| `LANE_AND_OBJECTS.cmd` | Lane overlay and road-related objects |
| `OBJECT_ONLY.cmd` | All YOLO11n classes |
| `LANE_ONLY.cmd` | Lane segmentation |
| `CANNY_ONLY.cmd` | Edges with thresholds 80 and 160 |
| `CANNY_CLASSIC.cmd` | Gaussian blur and thresholds 50 and 150. Press **Space** to toggle the original image. |

Run `LIST_CAMERAS.cmd` to inspect Windows camera names. The external launchers prefer a Logitech BRIO. If the name is ambiguous, choose a device from the list. Close other apps using the webcam before starting a preview.

## ROS 2 Humble

Start the camera publisher or Gazebo image bridge first. In [ros2](ros2), run `bash run_ros.sh objects` or `bash run_ros.sh canny` on Ubuntu 22.04. Windows users with the Ubuntu-22.04 WSL distribution can use the matching `.cmd` launchers in that folder.

| Input | Node | Output |
| --- | --- | --- |
| `/camera/image_raw` | `object_detection_node.py` | `/camera/detections` annotated image |
| `/camera/image_raw` | `camera_node.py` | `/camera/edges` grayscale image |

Both nodes preserve the original image header. They issue no flight commands. See [setup and troubleshooting](README.txt) for ROS dependencies, viewing the output, and camera options.

## Models and sample

- [YOLO11n](models/yolo11n.pt) performs object detection at confidence 0.45.
- [Lane segmentation](models/lane_best_150.pt) uses the project's trained model at confidence 0.25.
- [road_test.jpg](road_test.jpg) is the Ultralytics sample `bus.jpg`.

The public model copies omit machine-specific training paths. Both checkpoints include Ultralytics AGPL-3.0 metadata. See [Ultralytics licensing](https://ultralytics.com/license) for details.

## Troubleshooting

| Symptom | What to check |
| --- | --- |
| Windows preview cannot open the camera | Close other apps using the camera, then run `LIST_CAMERAS.cmd` and choose the intended device. |
| A launcher reports missing Python packages | Run `SETUP_WINDOWS.cmd` and retry from the same project folder. |
| A ROS node starts without receiving images | Check that the camera publisher or Gazebo bridge is running and use `ros2 topic hz /camera/image_raw` to check for incoming frames. |

## Project files

| Path | Role |
| --- | --- |
| [live_detection.py](live_detection.py) | Windows webcam preview and the offline image test. |
| [camera_sources.py](camera_sources.py) | Camera discovery and device selection. |
| [LAPTOP](LAPTOP) and [EXTERNAL_WEBCAM](EXTERNAL_WEBCAM) | Windows launchers for built-in and USB cameras. |
| [ros2](ros2) | Nodes and launchers for processing an existing ROS 2 image stream. |
| [models](models) and [road_test.jpg](road_test.jpg) | Model checkpoints and the offline test image. |

Related project · [x500_live](https://github.com/n00bly12-crypto/x500_live)
