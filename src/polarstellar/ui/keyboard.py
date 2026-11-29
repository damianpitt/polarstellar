"""Keep ordinary keyboard traversal available throughout the desktop application."""

from PySide6.QtCore import Qt


def enable_keyboard_navigation(application):
    """Let Tab and Shift+Tab reach every enabled, focusable Qt control in this process.

    Some native themes limit Tab traversal to text and list controls. On macOS
    this can skip contract format/durability selectors and action buttons even
    though those widgets have a Tab focus policy. Choose Qt's all-controls
    traversal before constructing windows, including later child dialogs.

    This changes only the current Qt application. It does not alter operating
    system keyboard/accessibility preferences, force disabled controls into the
    focus chain, or intercept normal text-editing keys and application shortcuts.
    """
    application.styleHints().setTabFocusBehavior(Qt.TabFocusBehavior.TabFocusAllControls)
