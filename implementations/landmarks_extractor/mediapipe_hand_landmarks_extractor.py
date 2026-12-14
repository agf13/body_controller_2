import mediapipe as mp
import cv2

from interfaces.landmark_extractor_interface import LandmarkExtractorInterface
from models.landmarks_set import LandmarksSet

class MediapipeHandLandmarksExtractor(LandmarkExtractorInterface):
    def __init__(self):
        self.model_path = 'resources/mediapipe/hand_landmarker.task'
        self.init_model()
        self.init_landmarks_map()
        self.init_landmarks_connections()
        self.landmarks_list = []
        

    def init_model(self):
        """Init the HandLandmarker object used internally by the class"""
        base_options = mp.tasks.BaseOptions
        hand_landmarker = mp.tasks.vision.HandLandmarker
        hand_landmarker_options = mp.tasks.vision.HandLandmarkerOptions
        vision_running_mode = mp.tasks.vision.RunningMode

        options = hand_landmarker_options(
            base_options = base_options(model_asset_path = self.model_path),
            running_mode = vision_running_mode.VIDEO,
            num_hands = 4,
            min_hand_detection_confidence = 0.5,
            min_hand_presence_confidence = 0.5,
            min_tracking_confidence = 0.5,
        )

        self.landmarker = hand_landmarker.create_from_options(options)


    def init_landmarks_map(self) -> dict[str, int]:
        self.landmarks_map_indexes = {
            'WRIST': 0,
            'THUMB_CMC': 1,
            'THUMB_MCP': 2,
            'THUMB_IP': 3,
            'THUMB_TIP': 4,
            'INDEX_FINGER_MCP': 5,
            'INDEX_FINGER_PIP': 6,
            'INDEX_FINGER_DIP': 7,
            'INDEX_FINGER_TIP': 8,
            'MIDDLE_FINGER_MCP': 9,
            'MIDDLE_FINGER_PIP': 10,
            'MIDDLE_FINGER_DIP': 11,
            'MIDDLE_FINGER_TIP': 12,
            'RING_FINGER_MCP': 13,
            'RING_FINGER_PIP': 14,
            'RING_FINGER_DIP': 15,
            'RING_FINGER_TIP': 16,
            'PINKY_MCP': 17,
            'PINKY_PIP': 18,
            'PINKY_DIP': 19,
            'PINKY_TIP': 20
        }


    def init_landmarks_connections(self):
        landmark_connection_strings = [
            ('WRIST', 'THUMB_CMC'),
	        ('WRIST', 'INDEX_FINGER_MCP'),
        	('WRIST', 'PINKY_MCP'),
        	('THUMB_CMC', 'THUMB_MCP'),
        	('THUMB_MCP', 'THUMB_IP'),
        	('THUMB_IP', 'THUMB_TIP'),
        	('INDEX_FINGER_MCP', 'INDEX_FINGER_PIP'),
            ('INDEX_FINGER_PIP', 'INDEX_FINGER_DIP'),
            ('INDEX_FINGER_DIP', 'INDEX_FINGER_TIP'),
            ('MIDDLE_FINGER_MCP', 'MIDDLE_FINGER_PIP'),
            ('MIDDLE_FINGER_PIP', 'MIDDLE_FINGER_DIP'),
            ('MIDDLE_FINGER_DIP', 'MIDDLE_FINGER_TIP'),
            ('RING_FINGER_MCP', 'RING_FINGER_PIP'),
            ('RING_FINGER_PIP', 'RING_FINGER_DIP'),
            ('RING_FINGER_DIP', 'RING_FINGER_TIP'),
            ('PINKY_MCP', 'PINKY_PIP'),
            ('PINKY_PIP', 'PINKY_DIP'),
            ('PINKY_DIP', 'PINKY_TIP'),
            ('INDEX_FINGER_MCP', 'MIDDLE_FINGER_MCP'),
            ('MIDDLE_FINGER_MCP', 'RING_FINGER_MCP'),
            ('RING_FINGER_MCP', 'PINKY_MCP')
        ]

        self.landmarks_connections_list = []
        for connection in landmark_connection_strings:
            index1 = self.landmarks_map_indexes[connection[0]]
            index2 = self.landmarks_map_indexes[connection[1]]
            self.landmarks_connections_list.append((index1, index2))

    def prepare_image(self, frame):
        """Converts the frame from cv2 format to mediapipe format"""
        rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        mp_image = mp.Image(image_format = mp.ImageFormat.SRGB, data = rgb_frame)

        return mp_image

    def get_landmarks(
            self,
            frame: numpy.ndarray,
            timestamp_ms: int,
            invert_hands: bool = True,
    ) -> list[LandmarksSet]:
        # get landmarks object from landmarker
        mp_image = self.prepare_image(frame)
        mp_result = self.landmarker.detect_for_video(mp_image, timestamp_ms)
        landmarks_list = []

        # invert hands if requestd
        #if invert_hands:
        #    mp_result = self.invert_hands(mp_result)
        mp_result = self.ensure_hand_correctness(mp_result)

        # convert to LandmarksSet
        height, width = frame.shape[:2]
        for index in range(len(mp_result.handedness)):
            landmarks_set = LandmarksSet(
                    mp_result.hand_landmarks[index],
                    mp_result.handedness[index][0].category_name,
                    self.landmarks_map_indexes['WRIST'],
                    width,
                    height
            )
            landmarks_list.append(landmarks_set)

        return landmarks_list

    def invert_hands(self, mp_result: object) -> object:
        inversion_map = {0: 1, 1: 0, 'Right': 'Left', 'Left': 'Right'}
        for index in range(len(mp_result.handedness)):
            current_handedness = mp_result.handedness[index][0]

            handedness_index = current_handedness.index
            category_name = current_handedness.category_name
            display_name = current_handedness.display_name

            mp_result.handedness[index][0].index = inversion_map[handedness_index]
            mp_result.handedness[index][0].category_name = inversion_map[category_name]
            mp_result.handedness[index][0].display_name = inversion_map[display_name]

        return mp_result

    def ensure_hand_correctness(self, mp_result: object) -> object:
        '''
        We enforce that on the right side of the frame to interpret the hand there as right
        and on the left side as left, regardless of the truth. This is needed in order
        to keep input generated by hands consistent
        '''
        inversion_map = {0: 1, 1: 0, 'Right': 'Left', 'Left': 'Right'}
        for index in range(len(mp_result.handedness)):
            current_handedness = mp_result.handedness[index][0]
            wrist = mp_result.hand_landmarks[index][0]

            category_name = current_handedness.category_name
            if (
                    category_name == 'Right' and wrist.x >= 0.5
                    or category_name == 'Left' and wrist.x < 0.5
            ):
                continue

            handedness_index = current_handedness.index
            display_name = current_handedness.display_name

            mp_result.handedness[index][0].index = inversion_map[handedness_index]
            mp_result.handedness[index][0].category_name = inversion_map[category_name]
            mp_result.handedness[index][0].display_name = inversion_map[display_name]

        return mp_result

    def landmarks_map(self) -> dict[str, int]:
        return self.landmarks_map_indexes

    def landmarks_connections(self) -> list[tuple[int, int]]:
        return self.landmarks_connections_list
