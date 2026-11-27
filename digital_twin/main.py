"""
Application Entry Point for 6-DOF Robot Arm Digital Twin & OLP System.
"""
import sys
import os
from pathlib import Path

# Ensure package root is in sys.path
PROJECT_ROOT = Path(__file__).resolve().parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

# Ensure Qt compatibility
if "QT_API" not in os.environ:
    os.environ["QT_API"] = "pyqt5"

from src.ui.qt_compat import QApplication, QPalette, QColor, Qt
from src.ui.main_window import MainWindow
from src.resources.icons import get_theme_icons


def setup_dark_theme(app: QApplication) -> None:
    """Applies a clean, modern CAD/OLP dark engineering theme to the Qt application."""
    app.setStyle("Fusion")
    palette = QPalette()

    # Refined neutral dark palette (VS Code / Visual Components standard)
    palette.setColor(QPalette.Window, QColor("#1e1e1e"))
    palette.setColor(QPalette.WindowText, QColor("#e0e0e0"))
    palette.setColor(QPalette.Base, QColor("#181818"))
    palette.setColor(QPalette.AlternateBase, QColor("#252526"))
    palette.setColor(QPalette.ToolTipBase, QColor("#2d2d30"))
    palette.setColor(QPalette.ToolTipText, QColor("#ffffff"))
    palette.setColor(QPalette.Text, QColor("#e0e0e0"))
    palette.setColor(QPalette.Button, QColor("#2d2d30"))
    palette.setColor(QPalette.ButtonText, QColor("#e0e0e0"))
    palette.setColor(QPalette.BrightText, QColor("#ffffff"))
    palette.setColor(QPalette.Highlight, QColor("#007acc"))
    palette.setColor(QPalette.HighlightedText, QColor("#ffffff"))

    app.setPalette(palette)

    chk_icon, radio_icon = get_theme_icons()

    # Clean typography, high-contrast controls, and visible checkmarks across all widgets
    app.setStyleSheet(f"""
        QWidget {{
            font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Roboto, "Helvetica Neue", Arial, sans-serif;
            font-size: 11px;
            color: #d4d4d4;
        }}
        QToolTip {{
            background-color: #252526;
            color: #ffffff;
            border: 1px solid #3f3f46;
            padding: 4px 8px;
            border-radius: 3px;
        }}
        QCheckBox {{
            color: #e0e0e0;
            font-size: 11px;
            font-weight: 500;
            spacing: 7px;
        }}
        QCheckBox:hover {{
            color: #ffffff;
        }}
        QCheckBox::indicator {{
            width: 15px;
            height: 15px;
            border: 1.5px solid #71717a;
            border-radius: 3px;
            background-color: #27272a;
        }}
        QCheckBox::indicator:hover {{
            border: 1.5px solid #0098ff;
            background-color: #3f3f46;
        }}
        QCheckBox::indicator:checked {{
            border: 1.5px solid #38bdf8;
            background-color: #007acc;
            image: url({chk_icon});
        }}
        QCheckBox::indicator:checked:hover {{
            border: 1.5px solid #7dd3fc;
            background-color: #0098ff;
        }}
        QCheckBox:disabled {{
            color: #666666;
        }}
        QCheckBox::indicator:disabled {{
            border: 1px solid #3f3f46;
            background-color: #1e1e1e;
        }}
        QRadioButton {{
            color: #e0e0e0;
            font-size: 11px;
            font-weight: 500;
            spacing: 7px;
        }}
        QRadioButton:hover {{
            color: #ffffff;
        }}
        QRadioButton::indicator {{
            width: 15px;
            height: 15px;
            border: 1.5px solid #71717a;
            border-radius: 8px;
            background-color: #27272a;
        }}
        QRadioButton::indicator:hover {{
            border: 1.5px solid #0098ff;
            background-color: #3f3f46;
        }}
        QRadioButton::indicator:checked {{
            border: 1.5px solid #38bdf8;
            background-color: #007acc;
            image: url({radio_icon});
        }}
        QRadioButton::indicator:checked:hover {{
            border: 1.5px solid #7dd3fc;
            background-color: #0098ff;
        }}
        QHeaderView::section {{
            background: #252526;
            color: #e0e0e0;
            font-weight: 600;
            font-size: 11px;
            border: 1px solid #333333;
            padding: 4px;
        }}
        QScrollBar:vertical {{
            background: #1e1e1e;
            width: 10px;
            margin: 0px;
        }}
        QScrollBar::handle:vertical {{
            background: #424242;
            min-height: 20px;
            border-radius: 5px;
        }}
        QScrollBar::handle:vertical:hover {{
            background: #616161;
        }}
        QScrollBar:horizontal {{
            background: #1e1e1e;
            height: 10px;
            margin: 0px;
        }}
        QScrollBar::handle:horizontal {{
            background: #424242;
            min-width: 20px;
            border-radius: 5px;
        }}
        QScrollBar::handle:horizontal:hover {{
            background: #616161;
        }}
        QScrollBar::add-line, QScrollBar::sub-line {{
            width: 0px;
            height: 0px;
        }}
        QGroupBox {{
            font-weight: 600;
            font-size: 11px;
            color: #e0e0e0;
            border: 1px solid #3f3f46;
            border-radius: 4px;
            margin-top: 14px;
            padding-top: 10px;
        }}
        QGroupBox::title {{
            subcontrol-origin: margin;
            subcontrol-position: top left;
            left: 8px;
            padding: 0 4px;
            color: #4fc1ff;
        }}
    """)


def main():
    app = QApplication(sys.argv)
    app.setApplicationName("RobotArmDigitalTwin")
    setup_dark_theme(app)

    window = MainWindow()
    window.show()

    sys.exit(app.exec_())


if __name__ == "__main__":
    main()
