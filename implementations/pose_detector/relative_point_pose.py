import math

from interfaces.pose_detector import PoseDetector
from interfaces.point_tracking_strategy import PointTrackingStrategy
from models.landmarks_set import LandmarksSet
from models.point import Point
from models.pose_result import PoseResult

class RelativePointPose(PoseDetector):
    def __init__(
            self,
            pose_id: str,
            hand: str,
            landmark_dynamic_index: int,
            landmark_center_index: int,
            radius: int,
            center_dead_zone: int
    ):
        self.pose_id = pose_id
        self.hand = hand
        self.landmark_dynamic_index = landmark_dynamic_index
        self.landmark_center_index = landmark_center_index
        self.radius = radius
        self.center_dead_zone = center_dead_zone

    def evaluate(self, landmarks_set: LandmarksSet) -> PoseResult | None:
        if not self.is_same_hand(landmarks_set.hand):
            return None

        dynamic_point = landmarks_set.pixel_points[self.landmark_dynamic_index]
        center_point = landmarks_set.pixel_points[self.landmark_center_index]

        x = dynamic_point.x - center_point.x
        y = dynamic_point.y - center_point.y

        x = min(self.radius, max(self.radius * -1, x))
        y = min(self.radius, max(self.radius * -1, y))

        if abs(x) < self.center_dead_zone and abs(y) < self.center_dead_zone:
            return PoseResult(self.pose_id, Point(0, 0))

        x = x / (self.radius - 1)
        y = y / (self.radius - 1)

        return PoseResult(self.pose_id, Point(x, y))
        
    def is_same_hand(self, hand: str) -> bool:
        return self.hand.lower() == hand.lower()
