# Gesture-to-Joystick Configuration

Configure hand gestures detected from video landmarks and map them to virtual joystick inputs. Currently, only **joystick** output devices are supported; mouse and keyboard mappings are planned for future releases.

## Prerequisites & Permissions (Linux)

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

## Hand Tracking Behavior

* **Two-hand limit:** Up to two hands are processed per frame.
* **Screen-position labeling:** Handedness is assigned by horizontal screen position rather than classifier labels—the hand on the left is always `left`, and the hand on the right is always `right`. This avoids transient MediaPipe handedness flips that corrupt gesture state.

## Landmark legend (needed for the config presented below)
<img width="1056" height="486" alt="hand_landmarks_legend" src="https://github.com/user-attachments/assets/9817dcc9-c123-4ac3-a78f-e95f515c56fe" />


## Configuration Workflow

Configuration has two stages:

1. **Define gesture detectors** under `detectors` using one of the supported detector types.
2. **Map detectors to device inputs** under `devices` by referencing each detector's `name`.

## Gesture Detectors

| Type | Purpose | Key Parameters |
| :--- | :--- | :--- |
| `pinch_pose` | Distance-based pinch detection between two landmarks | `landmarks`, `activation`, `deactivation`, `tracking_strategy` |
| `angle_detector` | Joint-angle threshold detection across three landmarks | `landmarks`, `activation_angle`, `deactivation_angle`, `tracking_strategy` |
| `relative_point_pose` | Offset/radial stick movement between two landmarks | `landmarks`, `radius`, `center_dead_zone` |

### Tracking Strategies

Tracking strategies define the output `Point` value returned when a gesture is detected. This is intended to allow button-like gestures (such as a pinch) to also drive analog inputs like a joystick or mouse cursor.

| Strategy | Description | Status |
| :--- | :--- | :--- |
| `middle_point` | Returns the midpoint between the two specified landmarks | Partially implemented |
| `fixed_point` | Returns a fixed reference point | Not yet implemented |
| `landmark_point` | Returns the position of a single landmark | Not yet implemented |

```yaml
tracking_strategy:
  type: "middle_point"
  landmarks: [8, 4]
```

* **Current limitation:** `middle_point` returns the raw midpoint between the specified landmarks, but it is **not yet bounded relative to an origin** to produce normalized `[-1, +1]` values on the X and Y axes. Even so, `tracking_strategy` must still be specified in the config for it to be valid.
* For normalized joystick movement, use the `relative_point_pose` detector, which returns the distance between two landmarks as a normalized point.

### Detector Examples

```yaml
detectors:
  - type: 'pinch_pose'
    name: 'pinky_thumb_pinch_left'
    hand: 'left'
    landmarks: [20, 4]
    activation: 20
    deactivation: 40
    tracking_strategy:
      type: "middle_point"
      landmarks: [20, 4]

  - type: 'angle_detector'
    name: 'index_curl_left'
    hand: 'left'
    landmarks: [8, 6, 5]
    activation_angle: 80
    deactivation_angle: 100
    tracking_strategy:
      type: "middle_point"
      landmarks: [8, 5]

  - type: 'relative_point_pose'
    name: 'middle_wrist_stick_left'
    hand: 'left'
    landmarks: [12, 9]
    radius: 80
    center_dead_zone: 50
```

> **Note:** Check YAML indentation before committing; nested keys under `detectors` and `devices` must be consistently indented.

## Device Mappings

Bind detector names to target actions inside `devices`. Each entry in `mappings` maps `<detector_name>: <action_name>`.

```yaml
devices:
  - name: "left_hand_joystick"
    device_type: "joystick"
    mappings:
      'index_thumb_pinch_left': 'press_south'
      'middle_thumb_pinch_left': 'press_east'
      'ring_thumb_pinch_left': 'press_north'
      'pinky_thumb_pinch_left': 'press_west'
      'middle_wrist_stick_left': 'left_joystick'

  - name: "right_hand_joystick"
    device_type: "joystick"
    mappings:
      'index_thumb_pinch_right': 'press_south'
      'middle_thumb_pinch_right': 'press_east'
      'ring_thumb_pinch_right': 'press_north'
      'pinky_thumb_pinch_right': 'press_west'
      'middle_wrist_stick_right': 'left_joystick'
```

## Supported Joystick Actions

| Action | Input Behavior | Status |
| :--- | :--- | :--- |
| `press_south` | Button press | Supported |
| `press_east` | Button press | Supported |
| `press_north` | Button press | Supported |
| `press_west` | Button press | Supported |
| `press_left_bumper` | Button press | Supported |
| `press_right_bumper` | Button press | Supported |
| `press_left_trigger` | Button press | Supported |
| `press_right_trigger` | Button press | Supported |
| `press_left_stick` | Button press | Supported |
| `press_right_stick` | Button press | Supported |
| `press_select` | Button press | Supported |
| `press_start` | Button press | Supported |
| `press_mode` | Button press | Supported |
| `press_dpad_up` | Button press | Supported |
| `press_dpad_down` | Button press | Supported |
| `press_dpad_left` | Button press | Supported |
| `press_dpad_right` | Button press | Supported |
| `left_joystick` | Axis / stick movement | Supported |
| `right_joystick` | Axis / stick movement | Supported |
| `left_analog_trigger` | Analog trigger | Not yet supported |
| `right_analog_trigger` | Analog trigger | Not yet supported |

## Joystick "rough" legend
<img width="1536" height="1024" alt="joystick_legend" src="https://github.com/user-attachments/assets/e186c5b5-00a2-4638-8047-cf655e242bbd" />


## Roadmap

* Origin-bounded normalization (`[-1, +1]`) for tracking strategies and implementation of `fixed_point` and `landmark_point`.
* Analog trigger output (`left_analog_trigger`, `right_analog_trigger`).
* Mouse and keyboard mapping targets.
