import sys
from PySide6 import QtCore, QtWidgets

class Window(QtWidgets.QWidget):
    def __init__(self):
        super().__init__()
        
        self.armed = False
        self.connected = False

        self.layout = QtWidgets.QVBoxLayout(self)
        self.setWindowTitle("Drone Control Panel")

        connection_layout = QtWidgets.QFormLayout()
        
        self.port_input = QtWidgets.QLineEdit("127.0.0.1:14550")
        connection_layout.addRow(QtWidgets.QLabel("Port:"), self.port_input)
        
        self.baud_input = QtWidgets.QLineEdit("57600")
        connection_layout.addRow(QtWidgets.QLabel("Baudrate:"), self.baud_input)
        
        self.connect_button = QtWidgets.QPushButton("Connect")
        
        self.layout.addLayout(connection_layout)
        self.layout.addWidget(self.connect_button)

        mode_layout = QtWidgets.QFormLayout()
        
        self.mode_select = QtWidgets.QComboBox()
        self.mode_select.addItems([
            "MODE 1", 
            "MODE 2", 
            "MODE 3", 
            "MODE 4", 
            "MODE 5", 
            "MODE 6"
        ])
        mode_layout.addRow(QtWidgets.QLabel("Mode:"), self.mode_select)
        
        self.set_mode_button = QtWidgets.QPushButton("Set Mode")
        
        self.layout.addLayout(mode_layout)
        self.layout.addWidget(self.set_mode_button)

        actions_layout = QtWidgets.QHBoxLayout()
        
        self.arm_button = QtWidgets.QPushButton("Arm")
        self.land_and_disarm_button = QtWidgets.QPushButton("Land and Disarm")
        
        actions_layout.addWidget(self.arm_button)
        actions_layout.addWidget(self.land_and_disarm_button)
        
        self.layout.addLayout(actions_layout)

        self.layout.addWidget(QtWidgets.QLabel("Log / Mode History:"))
        self.log_display = QtWidgets.QTextEdit()
        self.log_display.setReadOnly(True)
        self.layout.addWidget(self.log_display)

        self.connect_button.clicked.connect(self.toggle_connection)
        self.set_mode_button.clicked.connect(self.set_mode)
        self.arm_button.clicked.connect(self.arm)
        self.land_and_disarm_button.clicked.connect(self.land_and_disarm)
        
        self.update_ui_state()

    def log(self, message):
        self.log_display.append(message)
        print(message)

    def update_ui_state(self):
        self.set_mode_button.setEnabled(self.connected)
        self.arm_button.setEnabled(self.connected)
        self.land_and_disarm_button.setEnabled(self.connected)
        
        if self.connected:
            self.connect_button.setText("Disconnect")
        else:
            self.connect_button.setText("Connect")

    @QtCore.Slot()
    def toggle_connection(self):
        if not self.connected:
            self.log("Connecting")
            port = self.port_input.text()
            baud = self.baud_input.text()
            self.log(f"Port: {port} Baud: {baud}")
            self.connected = True
            self.log("Connected")
        else:
            self.log("Disconnecting")
            self.connected = False
            self.armed = False
            self.log("Disconnected.")
        
        self.update_ui_state()

    @QtCore.Slot()
    def set_mode(self):
        mode = self.mode_select.currentText()
        self.log(f"Mode: {mode}")

    @QtCore.Slot()
    def arm(self):
        self.armed = True
        self.log("ARMED")

    @QtCore.Slot()
    def land_and_disarm(self):
        self.armed = False
        self.log("DISARMED")

if __name__ == "__main__":
    app = QtWidgets.QApplication([])

    widget = Window()
    widget.resize(400, 500)
    widget.show()

    sys.exit(app.exec())