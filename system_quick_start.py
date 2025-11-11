# 這個專案將會開啟 pyqt5 gui 並快速啟動所有程式

# 按下按鈕生成 subterminal 並啟用以下
# ros2 launch omni_base_driver bringup_launch.py
# ros2 launch omni_base_nav rviz_view_launch.py
# ros2 run teleop_twist_keyboard teleop_twist_keyboard

import sys
import subprocess
import pexpect
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QVBoxLayout, QLabel

class ROSLauncher(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("NeuronBot 控制面板")
        self.setGeometry(300, 300, 300, 200)

        layout = QVBoxLayout()

        label = QLabel("請選擇要啟動的模組：")
        layout.addWidget(label)

        btn1 = QPushButton("啟動 Omni Base Driver")
        btn1.clicked.connect(self.launch_driver)
        layout.addWidget(btn1)

        btn2 = QPushButton("啟動 RViz")
        btn2.clicked.connect(self.launch_rviz)
        layout.addWidget(btn2)

        btn3 = QPushButton("啟動鍵盤遙控")
        btn3.clicked.connect(self.launch_teleop)
        layout.addWidget(btn3)

        self.setLayout(layout)


    def run_in_terminal(self, command):
        
        bash_script = f"""
            echo f
            sleep 0.5
            echo 3
            sleep 0.5
            {command}
            exec bash
        """

        subprocess.Popen([
            "gnome-terminal",
            "--", "bash", "-c", bash_script
        ])

    def launch_driver(self):
        self.run_in_terminal("ros2 launch omni_base_driver bringup_launch.py")

    def launch_rviz(self):
        self.run_in_terminal("ros2 launch omni_base_nav rviz_view_launch.py")

    def launch_teleop(self):
        self.run_in_terminal("ros2 run teleop_twist_keyboard teleop_twist_keyboard")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ROSLauncher()
    window.show()
    sys.exit(app.exec_())

