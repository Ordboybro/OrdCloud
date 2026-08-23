import sys
import traceback

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QApplication, QMessageBox

from config import APP_NAME, THEME
from ui.main_window import MainWindow


def _show_unhandled_exception(exc_type, exc_value, exc_traceback) -> None:
    """Show unexpected GUI errors instead of silently terminating the app."""
    traceback.print_exception(exc_type, exc_value, exc_traceback)

    if issubclass(exc_type, KeyboardInterrupt):
        sys.__excepthook__(exc_type, exc_value, exc_traceback)
        return

    message = "Произошла непредвиденная ошибка. Подробности выведены в консоль."
    QMessageBox.critical(None, APP_NAME, message)


def main() -> int:
    # Keep Qt rendering crisp on high-DPI displays while preserving the reference layout.
    QApplication.setHighDpiScaleFactorRoundingPolicy(
        Qt.HighDpiScaleFactorRoundingPolicy.PassThrough
    )

    app = QApplication(sys.argv)
    app.setApplicationName(APP_NAME)
    app.setOrganizationName("Ordboybro")
    app.setOrganizationDomain("github.com/Ordboybro")
    app.setApplicationDisplayName(APP_NAME)
    app.setStyle("Fusion")

    sys.excepthook = _show_unhandled_exception

    if THEME.exists():
        app.setStyleSheet(THEME.read_text(encoding="utf-8"))

    window = MainWindow()
    window.show()
    window.raise_()
    window.activateWindow()

    return app.exec()


if __name__ == "__main__":
    raise SystemExit(main())
