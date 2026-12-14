from abc import ABC, abstractmethod

class LandmarkExtractorInterface(ABC):
    @abstractmethod
    def get_landmarks(self, frame: numpy.ndarray, timestamp_ms: int) -> list:
        '''
        Finds the landmarks in the given frame

        Arguments:
            frame: the image from which to extract the landmarks

        Returns:
            list: a list of the landmarks
        '''
        pass

    @abstractmethod
    def landmarks_map(self) -> dict[str, int]:
        '''
        Gives a map of landmark name to index

        Returns:
            dict[str, int]: a dictionary of landmarks
                - str: the name of the landmark
                - int: the index of the landmark
        '''
        pass

    @abstractmethod
    def landmarks_connections(self) -> list[tuple[int, int]]:
        '''
        Gives a list of how landmarks should be connected

        Returns:
            list[tuple[int, int]]: list of connection pairs
                - tuple[int, int]: connection pairs
                    - int: index of first landmark
                    - int: index of second landmark
        '''
        pass
