from abc import ABC, abstractmethod
import numpy

class DisplayInterface(ABC):
    @abstractmethod
    def show(self, frame: numpy.ndarray):
        '''
        Displays the frame to the user

        Arguments:
            frame - a numpy.ndarray representing a camera photo
        '''
        pass

    @abstractmethod
    def should_close(self) -> bool:
        '''
        Checks for the closing condition

        Returns:
            bool: whether the display should close
        '''
        pass

    @abstractmethod
    def close(self):
        '''
        Logic for closing the display
        '''
        pass
