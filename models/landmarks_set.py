from models.point import Point

class LandmarksSet:
    '''
    Class to hold the landmarks points converted to pixel coordinates alongide a label and
    an anchor point to attach the label to.
    The anchor point can be used in order to decide if landmark detection wwas successful (we can
    void a detection if the anchor is not present, thus avoiding moments of few frames without
    landmarks impacting the inputs)
    '''

    def __init__(
            self,
            landmarks: list,
            hand: str, # hand side ('Left' or 'Right')
            anchor_index: int,
            width: int,
            height: int
    ):
        self.pixel_points = []              # list[Point] representing pixel coords of landmarks
        self.hand = hand                    # label for the landmark set
        self.anchor_index = anchor_index    # anchor landmark for various operations
        self.width = width
        self.height = height

        self.convert_to_pixel_coordinates(landmarks)

    def convert_to_pixel_coordinates(self, landmarks: list):
        for index in range(len(landmarks)):
            point = Point.from_landmark(landmarks, index, self.width, self.height)
            self.pixel_points.append(point)


