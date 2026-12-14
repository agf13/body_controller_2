
from interfaces.point_tracking_strategy import PointTrackingStrategy

from models.landmarks_set import LandmarksSet
from models.point import Point

class MiddlePoint(PointTrackingStrategy):
    def __init__(self, point_index_1: int, point_index_2: int):
        self.point_index_1 = point_index_1
        self.point_index_2 = point_index_2

    def evaluate(self, landmarks_set: LandmarksSet) -> Point:
        point1 = landmarks_set.pixel_points[self.point_index_1]
        point2 = landmarks_set.pixel_points[self.point_index_2]
        return point1.middle_pixel(point2)
