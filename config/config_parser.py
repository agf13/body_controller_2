import yaml

from implementations.device_controllers.joystick_controller import JoystickController
from implementations.pose_detector.angle_detector import AngleDetector
from implementations.pose_detector.pinch_pose import PinchPose
from implementations.pose_detector.relative_point_pose import RelativePointPose
from implementations.tracking_strategies.middle_point import MiddlePoint
from interfaces.device_controller import DeviceController
from interfaces.point_tracking_strategy import PointTrackingStrategy
from interfaces.pose_detector import PoseDetector

from models.device_config import DeviceConfig

class ConfigParser:
    def __init__(self, config_path):
        self.config_path = config_path

    def load_config(self) -> ([PoseDetector], [DeviceController]):
        detectors = []
        device_controllers = []

        with open(self.config_path, 'r', encoding='utf-8') as config:
            config_data = yaml.safe_load(config)
            detectors_config = config_data['detectors']
            devices_config = config_data['devices']

            detectors = self.create_detectors(detectors_config)
            device_controllers = self.create_devices(devices_config)

           
        return (detectors, device_controllers)

    def create_detectors(self, detectors_config: object) -> [PoseDetector]:
        detectors = []

        for detector_config in detectors_config:
            if detector_config['type'] == 'pinch_pose':
                detectors.append(self.create_pinch_detector(detector_config))
            elif detector_config['type'] == 'angle_detector':
                detectors.append(self.create_angle_detector(detector_config))
            elif detector_config['type'] == 'relative_point_pose':
                detectors.append(self.create_relative_point_pose(detector_config))

        return detectors

    def create_devices(self, devices_config: object) -> [DeviceController]:
        device_controllers = []

        for device_config in devices_config:
            if device_config['device_type'] == 'joystick':
                device_controllers.append(self.create_joystick_controller(device_config))

        return device_controllers

    def create_pinch_detector(self, pinch_config: object) -> PinchPose:
        name = pinch_config['name']
        hand = pinch_config['hand']
        landmark_indexes = pinch_config['landmarks']
        activation_distance = pinch_config['activation']
        deactivation_distance = pinch_config['deactivation']
        tracking_strategy = self.create_tracking_strategy(pinch_config['tracking_strategy'])

        return PinchPose(
                name,
                hand,
                landmark_indexes[0],
                landmark_indexes[1],
                tracking_strategy,
                activation_distance,
                deactivation_distance
        )

    def create_angle_detector(self, angle_config: object) -> AngleDetector:
        name = angle_config['name']
        hand = angle_config['hand']
        landmark_indexes = angle_config['landmarks']
        activation_angle = angle_config['activation_angle']
        deactivation_angle = angle_config['deactivation_angle']
        tracking_strategy = self.create_tracking_strategy(angle_config['tracking_strategy'])

        return AngleDetector(
                name,
                hand,
                landmark_indexes[0],
                landmark_indexes[1],
                landmark_indexes[2],
                tracking_strategy,
                activation_angle,
                deactivation_angle
        )

    def create_relative_point_pose(self, relative_config: object) -> RelativePointPose:
        name = relative_config['name']
        hand = relative_config['hand']
        landmark_indexes = relative_config['landmarks']
        radius = relative_config['radius']
        center_dead_zone = relative_config['center_dead_zone']

        return RelativePointPose(
                name,
                hand,
                landmark_indexes[0],
                landmark_indexes[1],
                radius,
                center_dead_zone
        )

    def create_tracking_strategy(self, tracking_config: object) -> PointTrackingStrategy:
        if tracking_config['type'] == 'middle_point':
            tracking_strategy = self.create_middle_point_tracking(tracking_config)

        return tracking_strategy

    def create_middle_point_tracking(self, tracking_config) -> MiddlePoint:
        tracking_indexes = tracking_config['landmarks']
        return MiddlePoint(tracking_indexes[0], tracking_indexes[1])

    def create_joystick_controller(self, joystick_config: object) -> JoystickController:
        name = joystick_config['name']
        device_type = joystick_config['device_type']
        mappings = joystick_config['mappings']
        device_config = DeviceConfig(name, device_type, mappings)

        return JoystickController(device_config)
        


