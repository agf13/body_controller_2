
from interfaces.point_tracking_strategy import PointTrackingStrategy

from models.landmarks_set import LandmarksSet
from models.point import Point

class FixedPoint(PointTrackingStrategy):
    def __init__(self, fixed_point: Point):
        self.fixed_point = fixed_point

    def evaluate(self, landmarks_set: LandmarksSet) -> Point:
        return self.fixed_point

