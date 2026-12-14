import cv2
import numpy
import time

from interfaces.camera_interface import CameraInterface

class DesktopCamera(CameraInterface):
    def __init__(self):
        self.init_camera()

    def init_camera(self):
        self.camera = cv2.VideoCapture(0)

        if not self.camera.isOpened:
            raise RuntimeError('Cannot open camera')

    def get_frame(self) -> tuple[numpy.ndarray, timestamp_ms]:
        is_success, frame = self.camera.read()

        if not is_success:
            raise RuntimeError('Cannot get frame')

        timestamp_ms = self.get_timestamp_ms()
        frame = cv2.flip(frame, 1) # mirror image

        return (frame, timestamp_ms)

    def get_timestamp_ms(self):
        return int(time.perf_counter() * 1000)

    def close(self):
        self.camera.release()
