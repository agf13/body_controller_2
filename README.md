# Control devices with the body

This projects allows control of different devices through gestures. Currently the only device implemented is the joystick. Future updates will add mouse and keyboard.

The project uses a configuration file to easily map gestures to desired input.

In order to run the project, please read the prerequiesites and the configuration rules.

## Prerequisites and gesture configurations
- [Prerequisites assumed before running](/docs/prerequisites.md)
- [Gesture configuration](/docs/gesture_to_joystick_configuration.md)

## Preview
https://github.com/user-attachments/assets/d3145cec-fdc0-48b2-9978-b7a4f5ebeaa3


## Roadmap

* Origin-bounded normalization (`[-1, +1]`) for tracking strategies and implementation of `fixed_point` and `landmark_point` (joystick).
* Analog trigger output (`left_analog_trigger`, `right_analog_trigger`) (joystick).
* Mouse and keyboard mapping targets.
