import math


class Point():
    def __init__(self, x = 0, y = 0, magnitude = 0):
        self.x = x
        self.y = y
        self.magnitude = magnitude

    @classmethod
    def from_landmark(
            cls,
            landmarks: list,
            landmark_index: int,
            width: int | None,
            height: int | None
    ):
        landmark = landmarks[landmark_index]
        # extract percent coordinatex x and y
        x = landmark.x
        y = landmark.y

        # convert percent coordinates to pixel coordinates
        if width != None and height != None:
            x = int(width * x)
            y = int(height * y)

        return cls(x, y)

    def distance(self, other: Point) -> float:
        dx = self.x - other.x
        dy = self.y - other.y

        return math.sqrt(dx*dx + dy*dy)

    def middle_pixel(self, other: Point) -> Point:
        x = int((self.x + other.x) / 2)
        y = int((self.y + other.y) / 2)

        return Point(x, y)


    def has_greater_x_than(self, other: Point) -> bool:
        return self.x >= other.x

    def has_greater_y_than(self, other: Point) -> bool:
        return self.y >= other.y

    def as_tuple(self) -> tuple[int, int]:
        return (self.x, self.y)

