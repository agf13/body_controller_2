import time
import cv2

from interfaces.camera_interface import CameraInterface
from interfaces.device_controller import DeviceController
from interfaces.display_interface import DisplayInterface
from interfaces.landmark_extractor_interface import LandmarkExtractorInterface

from implementations.analyzers.pose_analyzer import PoseAnalyzer
from implementations.camera.desktop_camera import DesktopCamera
from implementations.display.opencv_display import OpencvDisplay
from implementations.landmarks_extractor.mediapipe_hand_landmarks_extractor import (
        MediapipeHandLandmarksExtractor
)
from implementations.rendering.frame_renderer import FrameRenderer
from models.point import Point

class ApplicationController():
    def __init__(
            self,
            camera: CameraInterface,
            display: DisplayInterface,
            hand_extractor: LandmarkExtractorInterface,
            renderer: FrameRenderer,
            analyzer: PoseAnalyzer,
            device_controllers: list[DeviceController]
            ):
        self.camera = camera
        self.display = display
        self.hand_extractor = hand_extractor
        self.renderer = renderer
        self.analyzer = analyzer
        self.device_controllers = device_controllers

    def run(self):
        while True:
            # get frame and timestamp
            frame, timestamp_ms = self.get_frame(False)
            
            # get a list of LandmarksSet
            landmarks_list = self.hand_extractor.get_landmarks(frame, timestamp_ms)

            # draw landmarks on frame
            self.renderer.draw_hands(frame, landmarks_list)

            # process landmarks to position map
            pose_list = self.get_poses(landmarks_list)

            # use the poses
            self.run_device_controllers(pose_list)

            # display the frame
            self.display.show(frame) # display frame

            # exit the loop if the app is stopped by pressing 'q'
            if self.display.should_close():
                break

    def get_frame(self, use_privacy = False):
        frame, timestamp_ms = self.camera.get_frame()

        if use_privacy:
            frame = cv2.imread('ex.jpg')

        return (frame, timestamp_ms)

    def get_poses(self, landmarks_list: list[LandmarksSet]) -> list[PoseResult]:
        pose_list = []
        for landmark_set in landmarks_list:
            self.analyzer.update_landmarks_set(landmark_set)
            pose_list += self.analyzer.get_pose_list()

        return pose_list


    def run_device_controllers(self, pose_list: list[PoseResult]):
        for controller in self.device_controllers:
            controller.run(pose_list)

    def close(self):
        self.camera.close()
        self.display.close()
            

