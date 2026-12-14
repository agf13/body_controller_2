
from interfaces.pose_detector import PoseDetector

class DeviceConfig:
    def __init__(self, name: str, device_type: str, mappings: dict[str, str]):
        self.name = name                # name of the device
        self.device_type = device_type  # type of the device
        self.mappings = mappings        # mappings for gesture_name -> action_name



