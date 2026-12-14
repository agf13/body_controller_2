from abc import ABC, abstractmethod
import numpy

class CameraInterface(ABC):
    @abstractmethod
    def get_frame(self) -> tuple[numpy.ndarray, int]:
        '''
        Captures a frame from the camera

        Returns:
            tuple[numpy.ndarray, int]:
                - numpy.ndarray: image data
                - int:  timestamp in miliseconds
        '''
        pass

    def close(self):
        '''
        Logic to close the camera
        '''
        pass
