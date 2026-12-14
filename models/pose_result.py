from models.point import Point

class PoseResult:
    def __init__(self, pose_id: str, tracking_point: Point):
        self.pose_id = pose_id
        self.tracking_point = tracking_point
