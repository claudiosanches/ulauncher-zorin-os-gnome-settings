# Ulauncher Zorin OS GNOME Settings

Simple [Ulauncher](https://ulauncher.io) extension for opening Zorin OS GNOME Settings panels directly from search.

![screenshot](images/screenshot.gif)

## Installation

### Dependencies

This extension requires `gnome-control-center`, which is included with Zorin OS.

> **Note:** It is highly recommended to **restart Ulauncher** after installing the extension to ensure all settings keywords are correctly loaded.

### Via Ulauncher Interface

1. Open Ulauncher Settings -> Extensions -> Add extension.
2. Paste the following URL:
   `https://github.com/claudiosanches/ulauncher-zorin-os-gnome-settings`
3. Click **Add**.

### Manual Installation (Developer Version)

1. Open a terminal.
2. Create the Ulauncher extensions directory if it doesn't exist:
   ```bash
   mkdir -p ~/.local/share/ulauncher/extensions
   ```
3. Clone this repository into the extensions folder:
   ```bash
   git clone https://github.com/claudiosanches/ulauncher-zorin-os-gnome-settings ~/.local/share/ulauncher/extensions/com.github.claudiosanches.ulauncher-zorin-os-gnome-settings
   ```
4. Restart Ulauncher.

## Features

- Open Zorin OS GNOME Settings panels directly from Ulauncher search.
- Dedicated launcher keywords for common settings panels, including Appearance, Display, Keyboard, Mouse & Touchpad, Network, Power & Battery, Privacy & Security, Sound, Wi-Fi, and more.
- App-like search behavior using panel names instead of a command keyword.
- Uses `gnome-control-center` directly, so each result opens the native system settings panel.
- Settings panels can be disabled or renamed from Ulauncher's extension preferences.

## Usage

Open Ulauncher and search for the settings panel you want to open.

- Type a panel name, such as `Display Settings`, `Wi-Fi Settings`, or `Power & Battery Settings`.
- Press **Enter** to open the selected Zorin OS Settings panel.

## Credits

This project is based on and inspired by [ulauncher-gnome-settings](https://github.com/friday/ulauncher-gnome-settings) by Albin Larsson.

## License

This project is licensed under the terms of the MIT license. See the [LICENSE](LICENSE) file for details.
