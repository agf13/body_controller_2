
from interfaces.point_tracking_strategy import PointTrackingStrategy

from models.landmarks_set import LandmarksSet
from models.point import Point

class LandmarkPoint(PointTrackingStrategy):
    def __init__(self, landmark_index: int):
        self.landmark_index = landmark_index

    def evaluate(self, landmarks_set: LandmarksSet) -> Point:
        return landmarks_set.pixel_points[self.landmark_index]
