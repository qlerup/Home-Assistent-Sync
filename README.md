# Home Assistent Sync

Place one card per Home Assistant entity on the Core. Each card has its own entity type and entity selector in Studio.

## Setup

Install [UltraBar for Home Assistant](https://github.com/qlerup/UltrabarX4HomeAssistent) 0.3.0 or later and select the entities to expose. In Studio 0.52.60 or later, install this widget from the Store and drag it onto the bar. In Widget settings enter your Home Assistant URL and access token. Choose **Connect**, then choose an entity type and entity. Use **Refresh entities** after changing the integration selection. Save and deploy.

Keep Studio connected for live updates and commands. Each Studio installation connects to one Home Assistant server. The token is protected with Windows DPAPI on the PC. Use HTTPS when connecting over an untrusted network. Core receives the selected entity state. The package requires no Android permissions.

## Controls

Tap the bulb to turn a light on or off. A short pulse acknowledges the touch immediately. The bulb fills with light when Home Assistant reports it is on and shows an outline when it is off. Tap the switch control to toggle a switch. Press a momentary button to activate it once. Tap or drag the brightness, hue or white temperature strip on a light that supports it. On Studio 0.52.67 and later the blind follows a vertical drag, fades its open percentage in below the shade while dragging and fades it out two seconds after release and sends the requested position on release. Tap once to open or twice to close. The caption shows Opening or Closing for these gestures. Tapping a light briefly shows Turning on or Turning off below the bulb. Covers without positioning use directional open/close commands. Tap Stop on covers that support stopping. Sensors show the reading and unit. Offline entities cannot be controlled.

The declarative package uses Studio's native Home Assistant renderer on CB01 with LineOS 1.0.8 or 1.0.9. The Studio provider has been tested with a virtual lamp in Home Assistant Core 2026.11.1. Physical device support depends on the capabilities reported by the entity.

## Widget design

Edit `build_layout.py` and run `python build_layout.py` to regenerate `widget.json`. The package defines both card sizes, colours, artwork, labels, capability conditions and all touch areas. Studio provides the Home Assistant connection and renders the installed layout on both screens.
