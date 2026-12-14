import math

from interfaces.pose_detector import PoseDetector
from interfaces.point_tracking_strategy import PointTrackingStrategy
from models.landmarks_set import LandmarksSet
from models.point import Point
from models.pose_result import PoseResult

class AngleDetector(PoseDetector):
    def __init__(
            self,
            pose_id: str,
            hand: str,
            landmark_start_index: int,
            landmark_middle_index: int,
            landmark_end_index: int,
            tracking_strategy: PointTrackingStrategy,
            activation_angle: int,
            deactivation_angle: int,
    ):
        self.pose_id = pose_id
        self.hand = hand
        self.landmark_start_index = landmark_start_index
        self.landmark_middle_index = landmark_middle_index
        self.landmark_end_index = landmark_end_index
        self.tracking_strategy = tracking_strategy
        self.activation_angle = activation_angle
        self.deactivation_angle = deactivation_angle

        self.is_active = False

    def evaluate(self, landmarks_set: LandmarksSet):
        if not self.is_same_hand(landmarks_set.hand):
            return

        point_1 = landmarks_set.pixel_points[self.landmark_start_index]
        point_2 = landmarks_set.pixel_points[self.landmark_middle_index]
        point_3 = landmarks_set.pixel_points[self.landmark_end_index]

        line_21 = (point_1.x - point_2.x, point_1.y - point_2.y)
        line_23 = (point_3.x - point_2.x, point_3.y - point_2.y)

        magnitude_line_21 = math.hypot(line_21[0], line_21[1])
        magnitude_line_23 = math.hypot(line_23[0], line_23[1])

        if magnitude_line_21 == 0 or magnitude_line_23 == 0:
            return None

        dot_product = line_21[0] * line_23[0] + line_21[1] * line_23[1]

        cosine = dot_product / (magnitude_line_21 * magnitude_line_23)
        cosine = max(-1.0, min(1.0, cosine))

        angle = math.degrees(math.acos(cosine))

        if (
            angle < self.activation_angle
            or self.is_active and angle < self.deactivation_angle
        ):
            self.is_active = True 
            tracking_point = self.tracking_strategy.evaluate(landmarks_set)
            return PoseResult(self.pose_id, tracking_point)

        self.is_active = False
        return None


    def is_same_hand(self, hand: str):
        return self.hand.lower() == hand.lower()
