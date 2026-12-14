
from implementations.pose_detector.pinch_pose import PinchPose
from implementations.tracking_strategies.middle_point import MiddlePoint

from interfaces.point_tracking_strategy import PointTrackingStrategy
from interfaces.pose_detector import PoseDetector

from models.device_config import DeviceConfig
from models.landmarks_set import LandmarksSet
from models.point import Point
from models.pose_result import PoseResult

class PoseAnalyzer:
    def __init__(self, detectors: [PoseDetector]):
        self.detectors = detectors

    def update_landmarks_set(self, landmarks_set: LandmarksSet):
        self.landmarks_set = landmarks_set

    def get_pose_list(self) -> list[PoseResult]:
        '''
        Analyzes the landmarks_set and returns a list of poses as PoseResult elements

        Retunrns:
            list[PoseResult]: A list of PoseResult elements
        '''
        pose_list = []
        for detector in self.detectors:
            pose = detector.evaluate(self.landmarks_set)
            
            if pose != None:
                pose_list.append(pose)

        return pose_list
