# Learning assistant screen notes

This firmware keeps the official FoloToy AI Passport Xiaozhi product layout. The only display change for the first learning-assistant version is a replaceable character image in the existing emotion slot.

The device still talks to the official Xiaozhi cloud (`CONFIG_OTA_URL` remains `https://api.tenclass.net/xiaozhi/ota/`). Voice is chosen later in the Xiaozhi console; no cloned voice is packed into the firmware.

## Screen elements

| Element | Where it lives | Firmware change for v1 |
| --- | --- | --- |
| Status icons (network, mute, battery) | `main/display/lcd_display.cc` top bar | None |
| Status / notification text | `lcd_display.cc` status bar | None |
| Character / emotion | Center `emoji_box_`: `emoji_label_` or `emoji_image_` | Show packed `character.png` through the existing emoji collection |
| Chat subtitle | Bottom bar `chat_message_label_` | None |
| Activation QR, site hint, activation code | `LcdDisplay::ShowActivationCode` | None; still points at xiaozhi.me |
| Camera preview | `preview_image_` | Unused on this board (no camera) |
| Low-battery popup | `low_battery_popup_` | None |

## What the user still supplies

- Xiaozhi cloud account, device activation, and the learning-assistant role / voice in the console
- Optional replacement `main/assets/character/character.png`
- Wi-Fi credentials on the physical device
- A later flash of this firmware onto the single Passport; this tree is not flashed from the cloud build
