from abc import ABC, abstractmethod

from models.point import Point

class PointTrackingStrategy(ABC):
    def evaluate(self) -> Point:
        '''
        Returns the point we want to track

        Returns:
            point: a point as type Point
        '''
        pass
