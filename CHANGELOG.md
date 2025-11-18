# Changelog

## 0.0.1 - 2025-11-18

### Added
- Initial project setup.
- `main.py`: Created a basic Pygame window with the following features:
    - Window dimensions: Fullscreen mode, using current screen resolution.
    - Window title: "My Pygame Window".
    - Black background.
    - Event handling for closing the window.
    Added `Button` class for interactive UI elements.
    Implemented four central buttons: 'New Game', 'Load', 'Settings', and 'Quit'.
    'Quit' button functionality: Closes the game window upon click.
    `main.py`: Window is now resizable, and UI elements reposition dynamically on resize.
    `main.py`: Background color changed to white.
    Implemented Alt+Enter key combination to toggle between fullscreen and windowed mode (fullscreen uses native screen resolution).

### Fixed
- Button click events were not being processed; event handling loop updated to correctly dispatch events to buttons.
