CAMERA DETECTION

Use a Git checkout on a writable local drive. The ZIP contains guides and sample images.
Move the folder as a unit. The programs locate both models beside the code.
The original project folder is not needed. Python and ROS are not bundled.

WINDOWS WEBCAM

Open LAPTOP for the built-in camera or EXTERNAL_WEBCAM for the USB camera.
Double-click one launcher at a time. Press Q or Esc in the preview to exit.

  LANE_AND_OBJECTS.cmd         Lanes and road objects together
  OBJECT_ONLY.cmd              All YOLO11n object classes
  LANE_ONLY.cmd                Lane segmentation only
  CANNY_ONLY.cmd               Canny edges at 80 and 160
  CANNY_CLASSIC.cmd            Original Canny with blur at 50 and 150.
                               Press Space to toggle the original picture.

Each launcher checks Windows device names at startup. The external launcher
prefers a BRIO. OBS, virtual and infrared cameras are skipped. If a name is
ambiguous, choose a listed device by number or press Enter to cancel.
No edits are required. If the requested camera is missing, connect or enable
it and try again. LIST_CAMERAS.cmd shows the names without starting video.

TOP-LEVEL UTILITIES

  LIST_CAMERAS.cmd             Show available Windows cameras.
  SETUP_WINDOWS.cmd            Install Python packages if needed.
  TEST_WITHOUT_CAMERA.cmd      Run all four modes on road_test.jpg and save
                               PNGs in test_results. No camera or ROS required.

Close other programs using the webcam before starting the preview.
Combined mode shows people, bicycles, cars, motorcycles, buses, trucks,
traffic lights and stop signs. Object confidence is 0.45. Lane confidence
is 0.25. Canny thresholds are 80 and 160.

On the original PC, the launchers use the installed Windows py interpreter.
If packages are missing on another computer, install a supported 64-bit
Python with the py launcher and double-click SETUP_WINDOWS.cmd.

This optional setup needs internet access. Launchers prefer this local
environment when present. Recreate a virtual environment after moving it.
The Windows preview does not need Ubuntu, ROS 2, Gazebo or PX4.

ROS 2 HUMBLE (OPTIONAL)

With Ubuntu-22.04 in WSL and a publisher on /camera/image_raw, open ros2
and double-click either or both launchers. Stop a node with Ctrl+C.

  START_ROS_OBJECTS.cmd   YOLO11n annotated image on /camera/detections
  START_ROS_CANNY.cmd     Canny image on /camera/edges

In native Ubuntu, open a terminal inside ros2 and run one command per node.

  bash run_ros.sh objects
  bash run_ros.sh canny

In a separate Ubuntu terminal, use the viewer to select the output topic.

  source /opt/ros/humble/setup.bash
  ros2 run rqt_image_view rqt_image_view

Both nodes need ROS 2 Humble, rclpy, sensor_msgs, cv_bridge and system OpenCV.
The objects node uses the existing Ubuntu ~/yolo_env packages or the system
Ultralytics installation. Set YOLO_ENV to the absolute path of another
compatible Python 3.10 environment if needed. The optional Windows .venv
does not provide Linux libraries.

These nodes process an existing ROS image stream and preserve its header.
They do not start a camera, Gazebo, a bridge or any flight software.
The Windows webcam preview does not publish ROS messages. If the nodes wait
for images, check the publisher with ros2 topic hz /camera/image_raw.

The offline test uses the Ultralytics sample bus.jpg, packaged as road_test.jpg.
The preview checks operation only. The scene is not a lane accuracy benchmark.
