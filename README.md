# Camera Detection

English · [한국어](README.ko.md)

Run YOLO object detection, lane segmentation, or Canny edge detection with a built-in laptop camera or USB webcam on Windows. Two optional ROS 2 Humble nodes process images from any compatible camera publisher. The Windows preview and ROS nodes run independently.

## Try it without a camera

1. On Windows, install 64-bit Python with the `py` launcher. Download and extract the repository or clone it with Git.
2. Double-click `SETUP_WINDOWS.cmd` to install dependencies in a local virtual environment. This step requires an internet connection.
3. Run `TEST_WITHOUT_CAMERA.cmd`. Open `test_results` to see four PNG previews from the included sample image.

The sample exercises the processing pipeline. It does not measure lane detection accuracy.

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

Related project · [X500 Live Flight Monitor](https://github.com/n00bly12-crypto/x500_flight_monitor)
