"""
Script to capture updated high-resolution screenshots of Robot OLP Studio UI.
"""
import sys
import os
import time
from pathlib import Path

# Setup paths
PROJECT_ROOT = Path(__file__).resolve().parent.parent / "digital_twin"
sys.path.insert(0, str(PROJECT_ROOT))
os.environ["QT_API"] = "pyqt5"

from src.ui.qt_compat import QApplication, QTimer
from src.ui.main_window import MainWindow
from src.ui.calibration_dialog import CalibrationDialog
from src.ui.tool_dialog import ToolManagerDialog
from src.ui.workpiece_dialog import WorkpieceTransformDialog
from src.core.program import MotionStatement, GripperStatement, DelayStatement
from main import setup_dark_theme

def capture_all():
    app = QApplication(sys.argv)
    setup_dark_theme(app)

    win = MainWindow()
    win.resize(1380, 850)
    win.show()
    app.processEvents()

    # Populate a rich industrial program into statement_tree
    tree_panel = win.statement_tree
    tree_panel.program.statements.clear()
    sample_stmts = [
        MotionStatement(statement_type="PTP", target_id="P1", angles=[90, 90, 90, 90, 90, 20], speed_percent=100, duration_ms=1500, comment="Koti (Home Pose)"),
        MotionStatement(statement_type="PTP", target_id="P2", angles=[90, 70, 110, 90, 90, 20], speed_percent=100, duration_ms=1500, comment="Lähestyminen (Approach)"),
        MotionStatement(statement_type="LIN", target_id="P3", angles=[90, 50, 130, 40, 90, 20], speed_percent=50, duration_ms=3000, comment="Kosketus (Touchdown Pick A)"),
        GripperStatement(action="CLOSE", target_angle=180, duration_ms=500, comment="Koura kiinni (Tartu kappaleeseen)"),
        DelayStatement(duration_ms=500, comment="Viive 500 ms (Tartunta vahvistettu)"),
        MotionStatement(statement_type="LIN", target_id="P4", angles=[90, 70, 110, 90, 90, 180], speed_percent=50, duration_ms=3000, comment="Nosto turvakorkeuteen (Retract)"),
        MotionStatement(statement_type="PTP", target_id="P5", angles=[140, 70, 110, 90, 90, 180], speed_percent=80, duration_ms=1875, comment="Siirto pisteeseen B (Transfer)"),
        MotionStatement(statement_type="LIN", target_id="P6", angles=[140, 50, 130, 40, 90, 180], speed_percent=50, duration_ms=3000, comment="Lasku lavalle (Touchdown Place B)"),
        GripperStatement(action="OPEN", target_angle=20, duration_ms=500, comment="Koura auki (Vapauta kappale)"),
        DelayStatement(duration_ms=500, comment="Viive 500 ms (Vapautus)"),
        MotionStatement(statement_type="LIN", target_id="P7", angles=[140, 70, 110, 90, 90, 20], speed_percent=60, duration_ms=2500, comment="Vetäytyminen (Retract)"),
        MotionStatement(statement_type="PTP", target_id="P8", angles=[90, 90, 90, 90, 90, 20], speed_percent=100, duration_ms=1500, comment="Paluu kotiin (Return Home)"),
    ]
    for s in sample_stmts:
        tree_panel.program.statements.append(s)
    tree_panel.refresh_tree()
    app.processEvents()

    target_dir = Path(r"c:\Users\nasra\Downloads\Arduino\screenshots")
    target_dir.mkdir(parents=True, exist_ok=True)

    # 1. Workspace 0: Program (OLP)
    win._switch_workspace(0)
    app.processEvents()
    time.sleep(0.1)
    win.grab().save(str(target_dir / "01_full_window_program_olp.png"))
    print("Saved 01_full_window_program_olp.png")

    # 2. Workspace 1: Simulation
    win._switch_workspace(1)
    app.processEvents()
    time.sleep(0.1)
    win.grab().save(str(target_dir / "02_full_window_simulation.png"))
    print("Saved 02_full_window_simulation.png")

    # 3. Workspace 2: Layout & Connections
    win._switch_workspace(2)
    app.processEvents()
    time.sleep(0.1)
    win.grab().save(str(target_dir / "03_full_window_layout_connections.png"))
    print("Saved 03_full_window_layout_connections.png")

    # 4. Ribbon bar
    win._switch_workspace(0)
    app.processEvents()
    pix_win = win.grab()
    pix_ribbon = pix_win.copy(10, 10, win.width() - 20, 42)
    pix_ribbon.save(str(target_dir / "04_top_ribbon_workspace_bar.png"))
    print("Saved 04_top_ribbon_workspace_bar.png")

    # 5. Viewport 3D Toolbar
    # The toolbar is at the top of left_container
    # We can grab the visualizer's parent widget or calculate the top bar
    left_cont = win.visualizer_3d.parentWidget()
    if left_cont:
        pix_left = left_cont.grab()
        pix_tb = pix_left.copy(0, 0, pix_left.width(), 38)
        pix_tb.save(str(target_dir / "05_viewport_3d_toolbar.png"))
        print("Saved 05_viewport_3d_toolbar.png")

    # 6. 3D Viewport
    pix_vp = win.visualizer_3d.grab()
    pix_vp.save(str(target_dir / "06_3d_viewport_robot_workcell.png"))
    print("Saved 06_3d_viewport_robot_workcell.png")

    # 7. Connection bar
    pix_conn = win.conn_bar.grab()
    pix_conn.save(str(target_dir / "07_connection_bar.png"))
    print("Saved 07_connection_bar.png")

    # 8. Statement tree OLP panel
    pix_tree = win.statement_tree.grab()
    pix_tree.save(str(target_dir / "08_statement_tree_olp_panel.png"))
    print("Saved 08_statement_tree_olp_panel.png")

    # 9. Simulation player panel
    pix_sim = win.sim_panel.grab()
    pix_sim.save(str(target_dir / "09_simulation_player_panel.png"))
    print("Saved 09_simulation_player_panel.png")

    # 10. Compact jog panel
    pix_jog = win.compact_jog.grab()
    pix_jog.save(str(target_dir / "10_compact_jog_panel.png"))
    print("Saved 10_compact_jog_panel.png")

    # 11. Joint sliders presets
    pix_slider = win.slider_panel.grab()
    pix_slider.save(str(target_dir / "11_joint_sliders_presets.png"))
    print("Saved 11_joint_sliders_presets.png")

    # 12. Calibration dialog
    dlg_calib = CalibrationDialog(win.calibration, parent=win)
    dlg_calib.show()
    app.processEvents()
    dlg_calib.grab().save(str(target_dir / "12_dialog_calibration.png"))
    dlg_calib.close()
    print("Saved 12_dialog_calibration.png")

    # 13. Tool manager dialog
    dlg_tool = ToolManagerDialog(win.visualizer_3d.tool_manager, win)
    dlg_tool.show()
    app.processEvents()
    dlg_tool.grab().save(str(target_dir / "13_dialog_tool_manager.png"))
    dlg_tool.close()
    print("Saved 13_dialog_tool_manager.png")

    # 14. Workpiece dialog
    dlg_wp = WorkpieceTransformDialog([150, 50, 0], 25, lambda x,y,z,r: None, parent=win)
    dlg_wp.show()
    app.processEvents()
    dlg_wp.grab().save(str(target_dir / "14_dialog_workpiece_transform.png"))
    dlg_wp.close()
    print("Saved 14_dialog_workpiece_transform.png")

    win.close()
    print("ALL 14 SCREENSHOTS SUCCESSFULLY UPDATED!")

if __name__ == "__main__":
    capture_all()
