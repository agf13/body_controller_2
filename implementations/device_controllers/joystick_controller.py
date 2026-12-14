import evdev
from evdev import ecodes, AbsInfo
from typing import Callable

from interfaces.device_controller import DeviceController
from models.device_config import DeviceConfig
from models.point import Point
from models.pose_result import PoseResult

class JoystickController(DeviceController):
    def __init__(self, device_config: DeviceConfig):
        self.name = device_config.name
        self.mappings = device_config.mappings

        self.axis_min = -32768
        self.axis_max = 32767
        self.trigger_min = 0
        self.trigger_max = 32767

        self.init_device_capabilities()
        self.init_virtual_device()
        self.init_button_states()
        self.init_actions()

    def init_device_capabilities(self):
        self.buttons = {
            # Face buttons
            "south": ecodes.BTN_SOUTH,
            "east": ecodes.BTN_EAST,
            "north": ecodes.BTN_NORTH,
            "west": ecodes.BTN_WEST,

            # Shoulder buttons
            "left_bumper": ecodes.BTN_TL,
            "right_bumper": ecodes.BTN_TR,

            # Digital triggers
            "left_trigger": ecodes.BTN_TL2,
            "right_trigger": ecodes.BTN_TR2,

            # Stick buttons
            "left_stick": ecodes.BTN_THUMBL,
            "right_stick": ecodes.BTN_THUMBR,

            # Menu buttons
            "select": ecodes.BTN_SELECT,
            "start": ecodes.BTN_START,
            "mode": ecodes.BTN_MODE,

            # D-pad
            "dpad_up": ecodes.BTN_DPAD_UP,
            "dpad_down": ecodes.BTN_DPAD_DOWN,
            "dpad_left": ecodes.BTN_DPAD_LEFT,
            "dpad_right": ecodes.BTN_DPAD_RIGHT,
        }

        self.axes = {
            # Left joystick
            "left_x": ecodes.ABS_X,
            "left_y": ecodes.ABS_Y,

            # Right joystick
            "right_x": ecodes.ABS_RX,
            "right_y": ecodes.ABS_RY,

            # Analog triggers
            "left_trigger": ecodes.ABS_Z,
            "right_trigger": ecodes.ABS_RZ,
        }

        self.device_capabilities = {
            ecodes.EV_ABS: [
                (
                    ecodes.ABS_X,
                    AbsInfo(0, self.axis_min, self.axis_max, 0, 0, 0)
                ),
                (
                    ecodes.ABS_Y,
                    AbsInfo(0, self.axis_min, self.axis_max, 0, 0, 0)
                ),
                (
                    ecodes.ABS_RX,
                    AbsInfo(0, self.axis_min, self.axis_max, 0, 0, 0)
                ),
                (
                    ecodes.ABS_RY,
                    AbsInfo(0, self.axis_min, self.axis_max, 0, 0, 0)
                ),
                (
                    ecodes.ABS_Z,
                    AbsInfo(0, self.trigger_min, self.trigger_max, 0, 0, 0)
                ),
                (
                    ecodes.ABS_RZ,
                    AbsInfo(0, self.trigger_min, self.trigger_max, 0, 0, 0)
                ),
            ],

            ecodes.EV_KEY: list(self.buttons.values())
        }

    def init_virtual_device(self):
        self.device = evdev.UInput(
            self.device_capabilities,
            name=self.name
        )

    def init_button_states(self):
        self.button_states = {
            button_name: False
            for button_name in self.buttons
        }

    def normalize_axis(self, value: float):
        value = max(-1.0, min(1.0, value))
        return int(value * self.axis_max)

    def normalize_trigger(self, value: float):
        value = max(0.0, min(1.0, value))
        return int(value * self.trigger_max)

    # --------------------------------------------------
    # Generic button handler
    # --------------------------------------------------

    def update_button(self, button_name: str, is_pressed: bool):
        is_pressed = bool(is_pressed)

        if self.button_states[button_name] == is_pressed:
            return

        self.device.write(
            ecodes.EV_KEY,
            self.buttons[button_name],
            int(is_pressed)
        )

        self.device.syn()

        self.button_states[button_name] = is_pressed

    # --------------------------------------------------
    # Face buttons
    # --------------------------------------------------

    def update_south_button(self, pressed: bool):
        self.update_button("south", pressed)

    def update_east_button(self, pressed: bool):
        self.update_button("east", pressed)

    def update_north_button(self, pressed: bool):
        self.update_button("north", pressed)

    def update_west_button(self, pressed: bool):
        self.update_button("west", pressed)

    # --------------------------------------------------
    # Shoulder buttons
    # --------------------------------------------------

    def update_left_bumper(self, pressed: bool):
        self.update_button("left_bumper", pressed)

    def update_right_bumper(self, pressed: bool):
        self.update_button("right_bumper", pressed)

    # --------------------------------------------------
    # Digital triggers
    # --------------------------------------------------

    def update_left_trigger_button(self, pressed: bool):
        self.update_button("left_trigger", pressed)

    def update_right_trigger_button(self, pressed: bool):
        self.update_button("right_trigger", pressed)

    # --------------------------------------------------
    # Analog triggers
    # --------------------------------------------------

    def update_left_analog_trigger(self, value: Point):
        value = self.normalize_trigger(value.magnitude)

        self.device.write(
            ecodes.EV_ABS,
            ecodes.ABS_Z,
            value
        )

        self.device.syn()

    def update_right_analog_trigger(self, value: Point):
        value = self.normalize_trigger(value.magnitude)

        self.device.write(
            ecodes.EV_ABS,
            ecodes.ABS_RZ,
            value
        )

        self.device.syn()

    # --------------------------------------------------
    # Stick buttons
    # --------------------------------------------------

    def update_left_stick_button(self, pressed: bool):
        self.update_button("left_stick", pressed)

    def update_right_stick_button(self, pressed: bool):
        self.update_button("right_stick", pressed)

    # --------------------------------------------------
    # Menu buttons
    # --------------------------------------------------

    def update_select_button(self, pressed: bool):
        self.update_button("select", pressed)

    def update_start_button(self, pressed: bool):
        self.update_button("start", pressed)

    def update_mode_button(self, pressed: bool):
        self.update_button("mode", pressed)

    # --------------------------------------------------
    # D-pad
    # --------------------------------------------------

    def update_dpad_up(self, pressed: bool):
        self.update_button("dpad_up", pressed)

    def update_dpad_down(self, pressed: bool):
        self.update_button("dpad_down", pressed)

    def update_dpad_left(self, pressed: bool):
        self.update_button("dpad_left", pressed)

    def update_dpad_right(self, pressed: bool):
        self.update_button("dpad_right", pressed)

    # --------------------------------------------------
    # Joysticks
    # --------------------------------------------------

    def update_left_joystick(self, left_joystick: Point):
        left_x = self.normalize_axis(left_joystick.x)
        left_y = self.normalize_axis(left_joystick.y)

        self.device.write(
            ecodes.EV_ABS,
            ecodes.ABS_X,
            left_x
        )

        self.device.write(
            ecodes.EV_ABS,
            ecodes.ABS_Y,
            left_y
        )

        self.device.syn()

    def update_right_joystick(self, right_joystick: Point):
        right_x = self.normalize_axis(right_joystick.x)
        right_y = self.normalize_axis(right_joystick.y)

        self.device.write(
            ecodes.EV_ABS,
            ecodes.ABS_RX,
            right_x
        )

        self.device.write(
            ecodes.EV_ABS,
            ecodes.ABS_RY,
            right_y
        )

        self.device.syn()

    # --------------------------------------------------
    # Action mapping
    # --------------------------------------------------

    def init_actions(self):
        self.actions = {
            "press_south": self.update_south_button,
            "press_east": self.update_east_button,
            "press_north": self.update_north_button,
            "press_west": self.update_west_button,

            "press_left_bumper": self.update_left_bumper,
            "press_right_bumper": self.update_right_bumper,

            "press_left_trigger": self.update_left_trigger_button,
            "press_right_trigger": self.update_right_trigger_button,

            "left_analog_trigger": self.update_left_analog_trigger,
            "right_analog_trigger": self.update_right_analog_trigger,

            "press_left_stick": self.update_left_stick_button,
            "press_right_stick": self.update_right_stick_button,

            "press_select": self.update_select_button,
            "press_start": self.update_start_button,
            "press_mode": self.update_mode_button,

            "press_dpad_up": self.update_dpad_up,
            "press_dpad_down": self.update_dpad_down,
            "press_dpad_left": self.update_dpad_left,
            "press_dpad_right": self.update_dpad_right,

            "left_joystick": self.update_left_joystick,
            "right_joystick": self.update_right_joystick,
        }

    def get_action(self, action_name: str) -> Callable:
        return self.actions[action_name]

    def run(self, pose_result: list[PoseResult]):
        '''
        Use the actions relevant to this joystick.
        Unpress every button which is not specifically mapped as pressed this run.

        Arguments:
            pose_result: A list of PoseResult objects containing active gestures and
                         their related values
        '''
        button_actions = self.copy_button_actions() # used to unpress buttons
        axis_actions = self.copy_axis_actions() # used to release axis

        for pose in pose_result:
            pose_id = pose.pose_id
            tracking_point = pose.tracking_point

            if pose_id in self.mappings:
                action_name = self.mappings[pose_id]

                if action_name.startswith('press_'):
                    # it's a button
                    self.get_action(action_name)(True) # press the button
                    button_actions[action_name] = None # do not unpress it this run
                else:
                    # it's something with an axis
                    self.get_action(action_name)(tracking_point)
                    axis_actions[action_name] = None

        # unpress buttons which do not appear in the current pose list
        self.unpress_buttons(button_actions)
        self.release_axis(axis_actions)


    def copy_button_actions(self) -> dict[str, Callable]:
        button_actions = {
            name:action
            for name, action in self.actions.items() if name.startswith('press_')
        }

        return button_actions

    def copy_axis_actions(self) -> dict[str, Callable]:
        axis_actions = {
            name:action
            for name, action in self.actions.items() if not name.startswith('press_')
        }

        return axis_actions

    def unpress_buttons(self, button_actions: dict[str, Callable]):
        for name, action in button_actions.items():
            if action != None:
                action(False)

    def release_axis(self, axis_actions: dict[str, Callable]):
        for name, action in axis_actions.items():
            if action != None:
                action(Point(0,0,0))

    # --------------------------------------------------
    # Cleanup
    # --------------------------------------------------

    def close(self):
        self.device.close()

