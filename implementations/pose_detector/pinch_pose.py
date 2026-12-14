
from interfaces.pose_detector import PoseDetector
from interfaces.point_tracking_strategy import PointTrackingStrategy
from models.landmarks_set import LandmarksSet
from models.point import Point
from models.pose_result import PoseResult

class PinchPose(PoseDetector):
    def __init__(
            self,
            pose_id: str,
            hand: str,
            landmark_index_1: int,
            landmark_index_2: int,
            tracking_strategy: PointTrackingStrategy,
            activation_distance: int,
            deactivation_distance: int
    ):
        self.pose_id = pose_id
        self.hand = hand
        self.landmark_index_1 = landmark_index_1
        self.landmark_index_2 = landmark_index_2
        self.tracking_strategy = tracking_strategy
        self.activation_distance = activation_distance
        self.deactivation_distance = deactivation_distance

        self.is_active = False

    def evaluate(self, landmarks_set: LandmarksSet) -> PoseResult | None:
        if not self.is_same_hand(landmarks_set.hand):
            return None

        point1 = landmarks_set.pixel_points[self.landmark_index_1]
        point2 = landmarks_set.pixel_points[self.landmark_index_2]
        distance = point1.distance(point2)

        if (
                distance < self.activation_distance
                or (self.is_active and distance < self.deactivation_distance)
        ):
            self.is_active = True
            tracking_point = self.tracking_strategy.evaluate(landmarks_set)
            return PoseResult(self.pose_id, tracking_point)

        # This pose is not detected. Mark it as not active
        self.is_active = False
        return None

    def is_same_hand(self, hand: str) -> bool:
        return self.hand.lower() == hand.lower()

