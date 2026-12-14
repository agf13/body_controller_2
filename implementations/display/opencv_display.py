import cv2

from interfaces.display_interface import DisplayInterface

class OpencvDisplay(DisplayInterface):
    def __init__(self):
        pass

    def show(self, frame: numpy.ndarray):
        cv2.imshow('frame', frame)

    def should_close(self) -> bool:
        return cv2.waitKey(1) == ord('q')

    def close(self):
        cv2.destroyAllWindows()
