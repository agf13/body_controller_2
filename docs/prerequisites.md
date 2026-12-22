##### Fast links
- [Back to README](../README.md)
- [Gesture configuration](/docs/gesture_to_joystick_configuration.md)

## Prerequisites & Permissions (Linux)

This project uses the desktop's camera in order to take images and analyze them for hand landmarks.
This project uses Python's `evdev` library to emit virtual input events, which requires write permission to `/dev/uinput`.

1. **Add your user to the `uinput` group** (create the group first if it does not already exist):
   ```bash
   sudo usermod -aG uinput $USER
   ```
   *(You may need to log out and back in for group membership changes to take effect.)*

2. **Assign `/dev/uinput` to the `uinput` group:**
   ```bash
   sudo chgrp uinput /dev/uinput
   ```

3. **Grant read/write permissions to the group:**
   ```bash
   sudo chmod 660 /dev/uinput
   ```
   This grants read and write access to members of the `uinput` group while excluding execute permissions and revoking access from other users.

> **Note:** On many Linux distributions, manual `chgrp`/`chmod` changes to `/dev/uinput` reset after a reboot. You may want to re-run steps 2 and 3 after restarting, or configure a `udev` rule to persist them.

## Dependencies used
The main packages used (displayed as 'pip install' entries):
- pip install evdev
- pip install mediapipe
- pip install opencv-python
