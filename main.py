
from config.config_parser import ConfigParser
from application_controller import ApplicationController
from implementations.analyzers.pose_analyzer import PoseAnalyzer
from implementations.camera.desktop_camera import DesktopCamera
from implementations.display.opencv_display import OpencvDisplay
from implementations.landmarks_extractor.mediapipe_hand_landmarks_extractor import (
        MediapipeHandLandmarksExtractor
)
from implementations.pose_detector.pinch_pose import PinchPose
from implementations.rendering.frame_renderer import FrameRenderer
from implementations.tracking_strategies.middle_point import MiddlePoint

config_path = 'config/body_mapping.yaml'

def main():
    # init the implementations
    desktop_camera = DesktopCamera()
    display = OpencvDisplay()
    hand_landmarks_extractor = MediapipeHandLandmarksExtractor()
    renderer = FrameRenderer()

    config = ConfigParser(config_path)
    detectors, device_controllers = config.load_config()

    pose_analyzer = PoseAnalyzer(detectors)

    # init the application controller
    application_controller = ApplicationController(
            desktop_camera,
            display,
            hand_landmarks_extractor,
            renderer,
            pose_analyzer,
            device_controllers
            )

    application_controller.run()


def init_detectors() -> list[PoseDetector]:
    detectors = []
    point_index_1 = 8
    point_index_2 = 4

    tracking_strategy = MiddlePoint(point_index_1, point_index_2)

    pinch_pose = PinchPose(
            'index_thumb_pinch',
            point_index_1,
            point_index_2,
            tracking_strategy,
            20,
            60
    )

    detectors.append(pinch_pose)
    return detectors


# run the main program
main()
