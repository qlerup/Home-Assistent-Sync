# Home Assistent Sync

Use UltraBar Studio 0.52.95 or later on Windows or Ubuntu. Place one card per Home Assistant entity on the Core. Each card has its own entity type and entity selector in Studio.

## Setup

1. **Install the integration in Home Assistant.** In HACS, add `https://github.com/qlerup/UltrabarX4HomeAssistent` as a custom repository of type **Integration**. Download **UltraBar** (0.3.0 or later) and restart Home Assistant. For manual installation, see the [integration guide](https://github.com/qlerup/UltrabarX4HomeAssistent#readme).
2. **Choose what to share.** Go to **Settings > Devices & services > Add integration > UltraBar**. Select whole entity types, individual entities, or both. For example, select `light` to include all current and future lights, or select just `light.desk` to share one lamp. You can exclude individual entities from a selected type. All entity types can share their state. The available controls depend on the entity.
3. **Connect Studio.** Install **Home Assistent Sync** from the Studio Store and drag it onto the Core layout. In its settings, enter the Home Assistant URL reachable from your PC and a long-lived access token. Create the token under **Security > Long-lived access tokens** in your Home Assistant user profile. Choose **Connect**.
4. **Put an entity on Core.** Choose the entity type and the specific entity in the widget settings. Check the card in the preview, save your draft and select **Deploy to Core**. Add another card for each additional entity you want to display.

To share more entities later, open **Configure** on the UltraBar integration in Home Assistant and save your selection. In Studio, choose **Refresh entities**. The newly shared entities are now available to pick for your cards.

Keep Studio connected for live updates and commands. Each Studio installation connects to one Home Assistant server. Studio protects the token on the PC using Windows DPAPI or the Ubuntu keyring. Use HTTPS when connecting over an untrusted network. Core receives the selected entity state. The package requires no Android permissions.

## Controls

Tap the bulb to turn a light on or off. A short pulse acknowledges the touch immediately. The bulb fills with light when Home Assistant reports it is on and shows an outline when it is off. Tap the switch control to toggle a switch. Press a momentary button to activate it once. Tap or drag the brightness, hue or white temperature strip on a light that supports it. On Studio 0.52.67 and later the blind follows a vertical drag, fades its open percentage in below the shade while dragging and fades it out two seconds after release and sends the requested position on release. Tap once to open or twice to close. The caption shows Opening or Closing for these gestures. Tapping a light briefly shows Turning on or Turning off below the bulb. Covers without positioning use directional open/close commands. Tap Stop on covers that support stopping. Sensors show the reading and unit. Offline entities cannot be controlled.

The declarative package uses Studio's native Home Assistant renderer on CB01 with LineOS 1.0.8 or 1.0.9. The Studio provider has been tested with a virtual lamp in Home Assistant Core 2026.11.1. Physical device support depends on the capabilities reported by the entity.

## Widget design

Edit `build_layout.py` and run `python build_layout.py` to regenerate `widget.json`. The same package defines the PC connection form, per-card settings, entity calculations, both layouts, colours, touch areas and Core feedback timings and captions. Existing entity selections and colours are preserved when you update and deploy. Studio provides the Home Assistant connection and renders the installed layout on both screens.
