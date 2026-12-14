from abc import ABC, abstractmethod

from models.landmarks_set import LandmarksSet
from models.pose_result import PoseResult

class PoseDetector(ABC):
    @abstractmethod
    def evaluate(self, landmarks_set: LandmarksSet) -> PoseResult | None:
        '''
        Evaluate if a certain pose is present

        Returns:
            PoseResult: the pose detected
            None: the serached pose was not detected
        '''
        pass
