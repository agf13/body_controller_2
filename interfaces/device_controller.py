from abc import ABC, abstractmethod

from models.pose_result import PoseResult

class DeviceController(ABC):
    @abstractmethod
    def run(self, pose_results: list[PoseResult]):
        '''
        Checks the list of results and runs every action mapped to this controller

        Arguments:
            pose_results: a list of PoseResult entities
        '''
        pass

