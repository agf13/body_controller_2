import cv2
import numpy

import constants.colors as my_colors
from models.landmarks_set import LandmarksSet
from models.point import Point

class FrameRenderer():
    def draw_point(self, frame: numpy.ndarray, point: Point, color: tuple(int, int, int)):
        '''
        Draw a filled circle at the given coordinates

        Arguments:
            frame: image data
            point: the point where to draw
            color: the color to use
        '''
        cv2.circle(frame, point.as_tuple(), 5, color, -1) 

    def draw_line(
            self,
            frame: numpy.ndarray,
            start_point: Point,
            end_point: Point,
            color: tuple(int, int, int)
    ):
        """Draw a single line between 2 given points with the given color"""

        cv2.line(frame, start_point.as_tuple(), end_point.as_tuple(), color, 3)

    def draw_hands(
            self,
            frame: numpy.ndarray,
            landmarks_list: list[LandmarksSet],
    ):
        '''
        Draw the hand landmarks

        Arguments:
            frame: image data as numpy.ndarray
            landmarks: a list of LandmarksSet
            landmarks_map: a map from landmark name to index
        '''

        # for every element, draw the points and label
        for landmarks_set in landmarks_list:
            # draw the given points
            label = landmarks_set.hand
            pixel_points = landmarks_set.pixel_points
            anchor_index = landmarks_set.anchor_index
            self.draw_hand_landmarks(frame, pixel_points)

            # draw the associated label
            anchor_point = pixel_points[anchor_index]
            self.draw_hand_label(frame, label, anchor_point)

        # draw a dividing line
        self.draw_split_screen(frame)

    def draw_split_screen(self, frame):
        height, width = frame.shape[:2]
        bottom_middle = Point(int(width/2), 0)
        top_middle = Point(int(width/2), height)
        color = my_colors.BLUE_BGR

        self.draw_line(frame, bottom_middle, top_middle, color)

    def draw_hand_landmarks(self, frame: numpy.ndarray, landmarks_points: list[Point]):
        '''
        Draw on the frame the landmarks and the hand side

        Arguments:
            frame: image data
            landmarks: only the hand_landmarks list for the hand to draw
            handedness: a string with the value "Left" or "Right"
        '''

        color = my_colors.RED_BGR

        for point in landmarks_points:
            self.draw_point(frame, point, color)

    def draw_hand_label(self, frame: numpy.ndarray, label: str, anchor_point: Point):
        # adjust coordinates to not overlap with the landmark
        p = Point(anchor_point.x, anchor_point.y)
        p.x -= 30
        p.y += 40
        color = my_colors.BLUE_BGR

        # draw label
        cv2.putText(
                frame,
                label,
                p.as_tuple(),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                color,
                2, cv2.LINE_AA
        )

