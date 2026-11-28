import sys

from About import AboutWindow
from Graph import GraphWindow
from Body import Body
from PySide6.QtCore import Qt, QTimer

from PySide6.QtWidgets import (
    QApplication,
    QComboBox,
    QDoubleSpinBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QSlider,
    QVBoxLayout,
    QWidget,
)


class HeatTransfer(QWidget):
    def __init__(self):
        super().__init__()
        self.about_window = AboutWindow()
        self.graph_window = GraphWindow(self)
        self.setupUI()
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.timer_method)
        self.time_history = []
        self.body1_temp_history = []
        self.body2_temp_history = []

    def setupUI(self):
        self.setWindowTitle("Heat Transfer Simulation")
        self.setStyleSheet(
            """
            QWidget {
                color: #111111;
                background-color: #eeeeee;
                font-size: 14px;
            }
            QLabel {
                color: #111111;
            }
            QDoubleSpinBox {
                color: #111111;
                background-color: #ffffff;
                border: 1px solid #a6a6a6;
                border-radius: 6px;
                padding: 5px;
                min-height: 24px;
            }
            QComboBox {
                color: #111111;
                background-color: #ffffff;
                border: 1px solid #a6a6a6;
                border-radius: 6px;
                padding: 5px;
                min-height: 24px;
            }
            QComboBox QAbstractItemView {
                color: #111111;
                background-color: #ffffff;
                selection-background-color: #b7d9f2;
            }
            QSlider::groove:vertical {
                background: #b7b7b7;
                width: 7px;
                border-radius: 3px;
            }
            QSlider::handle:vertical {
                background: #4aa3df;
                height: 14px;
                margin: 0 -5px;
                border: 1px solid #888888;
                border-radius: 6px;
            }
            QPushButton {
                color: #111111;
                background-color: #dddddd;
                border: 1px solid #777777;
                border-radius: 6px;
                font-weight: bold;
                padding: 7px 12px;
            }
            QPushButton:hover {
                background-color: #c7dff3;
            }
            QPushButton:checked {
                color: #ffffff;
                background-color: #4aa3df;
            }
            """
        )

        display_style = (
            "color: #111111; background-color: #ffffff; border: 1px solid #a6a6a6; "
            "border-radius: 6px; padding: 5px;"
        )

        material_options = [
            ("Water", 4184),
            ("Aluminum", 897),
            ("Copper", 385),
            ("Iron", 449),
            ("Steel", 490),
            ("Glass", 840),
            ("Wood", 1700),
            ("Lead", 128),
            ("Silver", 235),
            ("Gold", 129),
        ]

        # ---------- Body 1 ----------
        self.body1_label = QLabel()
        self.body1_label.setFixedSize(120, 180)
        self.body1_label.setStyleSheet(
            "background-color: rgb(255, 0, 0); border: 1px solid #cc0000; border-radius: 10px;"
        )

        self.body1_slider = QSlider(Qt.Orientation.Vertical)
        self.body1_slider.setRange(0, 200)
        self.body1_slider.setValue(200)
        self.body1_slider.setFixedSize(24, 180)

        self.body1_temp = QLabel("200.0 °C")
        self.body1_temp.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.body1_temp.setFixedWidth(132)
        self.body1_temp.setStyleSheet(display_style)
        

        self.body1_mass = QDoubleSpinBox()
        self.body1_mass.setRange(0.01, 1000000.0)
        self.body1_mass.setDecimals(2)
        self.body1_mass.setSuffix(" kg")
        self.body1_mass.setValue(10.0)
        self.body1_mass.setFixedWidth(128)

        self.body1_hcap = QComboBox()
        for name, value in material_options:
            self.body1_hcap.addItem(f"{name} ({value} J/kg°C)", value)
        self.body1_hcap.setCurrentIndex(1)
        self.body1_hcap.setFixedWidth(190)

        self.body1_hcap_value = QDoubleSpinBox()
        self.body1_hcap_value.setRange(0.01, 100000.0)
        self.body1_hcap_value.setDecimals(2)
        self.body1_hcap_value.setValue(self.body1_hcap.currentData())
        self.body1_hcap_value.setFixedWidth(128)
        self.body1_hcap_value.setToolTip("Choose a material or type a custom value")

        body1_visuals = QHBoxLayout()
        body1_visuals.setSpacing(14)
        body1_visuals.addWidget(self.body1_slider)
        body1_visuals.addWidget(self.body1_label)

        body1_temp_label = QLabel("Temp")
        body1_temp_label.setFixedWidth(110)
        body1_temp_row = QHBoxLayout()
        body1_temp_row.addWidget(body1_temp_label)
        body1_temp_row.addWidget(self.body1_temp)

        body1_mass_label = QLabel("Mass")
        body1_mass_label.setFixedWidth(110)
        body1_mass_row = QHBoxLayout()
        body1_mass_row.addWidget(body1_mass_label)
        body1_mass_row.addWidget(self.body1_mass)

        body1_hcap_label = QLabel("Material")
        body1_hcap_label.setFixedWidth(110)
        body1_hcap_row = QHBoxLayout()
        body1_hcap_row.addWidget(body1_hcap_label)
        body1_hcap_row.addWidget(self.body1_hcap)

        body1_hcap_value_label = QLabel("H.Cap [J/kg°C]")
        body1_hcap_value_label.setFixedWidth(110)
        body1_hcap_value_row = QHBoxLayout()
        body1_hcap_value_row.addWidget(body1_hcap_value_label)
        body1_hcap_value_row.addWidget(self.body1_hcap_value)

        body1_layout = QVBoxLayout()
        body1_layout.setSpacing(12)
        body1_layout.addLayout(body1_visuals)
        body1_layout.addLayout(body1_temp_row)
        body1_layout.addLayout(body1_mass_row)
        body1_layout.addLayout(body1_hcap_row)
        body1_layout.addLayout(body1_hcap_value_row)
        body1_layout.addStretch()
        body1_layout.setAlignment(body1_visuals, Qt.AlignmentFlag.AlignRight | Qt.AlignmentFlag.AlignTop)

        # ---------- Center: sigma, rod, buttons ----------
        self.sigma = QDoubleSpinBox()
        self.sigma.setRange(0.0, 1000000.0)
        self.sigma.setDecimals(2)
        self.sigma.setValue(1.0)
        self.sigma.setFixedWidth(150)

        rod_label = QLabel()
        rod_label.setFixedSize(280, 28)
        rod_label.setStyleSheet(
            "background-color: #aaaaaa; border: 1px solid #888888; border-radius: 6px;"
        )

        time_label = QLabel("Time (s)")
        self.timer_display = QLabel("0.00")
        self.timer_display.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.timer_display.setFixedWidth(120)
        self.timer_display.setStyleSheet(display_style)
        

        time_row = QHBoxLayout()
        time_row.addStretch()
        time_row.addWidget(time_label)
        time_row.addWidget(self.timer_display)
        time_row.addStretch()

        sigma_layout = QVBoxLayout()
        sigma_layout.addWidget(QLabel("Conductivity (sigma)"), alignment=Qt.AlignmentFlag.AlignHCenter)
        sigma_layout.addWidget(self.sigma, alignment=Qt.AlignmentFlag.AlignHCenter)

        self.start_button = QPushButton("Start")
        self.start_button.setCheckable(True)
        self.graph_button = QPushButton("Graphs")
        self.about_button = QPushButton("About")
        for button in (self.start_button, self.graph_button, self.about_button):
            button.setFixedSize(128, 48)

        buttons_layout = QVBoxLayout()
        buttons_layout.setSpacing(10)
        buttons_layout.addWidget(self.start_button, alignment=Qt.AlignmentFlag.AlignHCenter)
        buttons_layout.addWidget(self.graph_button, alignment=Qt.AlignmentFlag.AlignHCenter)
        buttons_layout.addWidget(self.about_button, alignment=Qt.AlignmentFlag.AlignHCenter)

        center_layout = QVBoxLayout()
        center_layout.addLayout(sigma_layout)
        center_layout.addSpacing(25)
        center_layout.addWidget(rod_label, alignment=Qt.AlignmentFlag.AlignHCenter)
        center_layout.addSpacing(10)
        center_layout.addLayout(time_row)
        center_layout.addStretch()
        center_layout.addLayout(buttons_layout)
        center_layout.addSpacing(90)

        # ---------- Body 2 ----------
        self.body2_label = QLabel()
        self.body2_label.setFixedSize(120, 180)
        self.body2_label.setStyleSheet(
            "background-color: rgb(0, 0, 255); border: 1px solid #222222; border-radius: 10px;"
        )

        self.body2_slider = QSlider(Qt.Orientation.Vertical)
        self.body2_slider.setRange(0, 200)
        self.body2_slider.setValue(0)
        self.body2_slider.setFixedSize(24, 180)

        self.body2_temp = QLabel("0.0 °C")
        self.body2_temp.setAlignment(Qt.AlignmentFlag.AlignCenter)
        self.body2_temp.setFixedWidth(132)
        self.body2_temp.setStyleSheet(display_style)

        self.body2_mass = QDoubleSpinBox()
        self.body2_mass.setRange(0.01, 1000000.0)
        self.body2_mass.setDecimals(2)
        self.body2_mass.setSuffix(" kg")
        self.body2_mass.setValue(10.0)
        self.body2_mass.setFixedWidth(128)

        self.body2_hcap = QComboBox()
        for name, value in material_options:
            self.body2_hcap.addItem(f"{name} ({value} J/kg°C)", value)
        self.body2_hcap.setCurrentIndex(2)
        self.body2_hcap.setFixedWidth(190)

        self.body2_hcap_value = QDoubleSpinBox()
        self.body2_hcap_value.setRange(0.01, 100000.0)
        self.body2_hcap_value.setDecimals(2)
        self.body2_hcap_value.setValue(self.body2_hcap.currentData())
        self.body2_hcap_value.setFixedWidth(128)
        self.body2_hcap_value.setToolTip("Choose a material or type a custom value")

        body2_visuals = QHBoxLayout()
        body2_visuals.setSpacing(14)
        body2_visuals.addWidget(self.body2_label)
        body2_visuals.addWidget(self.body2_slider)

        body2_temp_label = QLabel("Temp")
        body2_temp_label.setFixedWidth(110)
        body2_temp_row = QHBoxLayout()
        body2_temp_row.addWidget(self.body2_temp)
        body2_temp_row.addWidget(body2_temp_label)

        body2_mass_label = QLabel("Mass")
        body2_mass_label.setFixedWidth(110)
        body2_mass_row = QHBoxLayout()
        body2_mass_row.addWidget(self.body2_mass)
        body2_mass_row.addWidget(body2_mass_label)

        body2_hcap_label = QLabel("Material")
        body2_hcap_label.setFixedWidth(110)
        body2_hcap_row = QHBoxLayout()
        body2_hcap_row.addWidget(self.body2_hcap)
        body2_hcap_row.addWidget(body2_hcap_label)

        body2_hcap_value_label = QLabel("H.Cap [J/kg°C]")
        body2_hcap_value_label.setFixedWidth(110)
        body2_hcap_value_row = QHBoxLayout()
        body2_hcap_value_row.addWidget(self.body2_hcap_value)
        body2_hcap_value_row.addWidget(body2_hcap_value_label)

        body2_layout = QVBoxLayout()
        body2_layout.setSpacing(12)
        body2_layout.addLayout(body2_visuals)
        body2_layout.addLayout(body2_temp_row)
        body2_layout.addLayout(body2_mass_row)
        body2_layout.addLayout(body2_hcap_row)
        body2_layout.addLayout(body2_hcap_value_row)
        body2_layout.addStretch()
        body2_layout.setAlignment(body2_visuals, Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignTop)

        # ---------- Main layout ----------
        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(18, 14, 18, 14)
        main_layout.setSpacing(0)
        main_layout.addLayout(body1_layout)
        main_layout.addLayout(center_layout)
        main_layout.addLayout(body2_layout)
        self.setLayout(main_layout)
        self.resize(800, 470)

        self.about_button.clicked.connect(self.show_about)
        self.graph_button.clicked.connect(self.show_graph)
        self.body1_slider.valueChanged.connect(self.left_temperature_changed)
        self.body2_slider.valueChanged.connect(self.right_temperature_changed)
        self.body1_hcap.currentIndexChanged.connect(self.body1_material_changed)
        self.body2_hcap.currentIndexChanged.connect(self.body2_material_changed)
        self.start_button.toggled.connect(self.start_stop_button_method)
        

    def show_about(self):
        self.about_window.show()

    def show_graph(self):
        self.graph_window.show()

    def left_temperature_changed(self, value):
        self.body1_temp.setText(f"{value:.1f} °C")
        red = int(value / 200 * 255)
        blue = 255-red
        self.body1_label.setStyleSheet(
            f"background-color: rgb({red}, 0, {blue}); border-radius: 10px;"
        )

    def right_temperature_changed(self, value):
        self.body2_temp.setText(f"{value:.1f} °C")
        red = int(value / 200 * 255)
        blue = 255-red
        self.body2_label.setStyleSheet(
            f"background-color: rgb({red}, 0, {blue}); border-radius: 10px;"
        )

    def body1_material_changed(self):
        self.body1_hcap_value.setValue(self.body1_hcap.currentData())

    def body2_material_changed(self):
            self.body2_hcap_value.setValue(self.body2_hcap.currentData())
    def start_stop_button_method(self, checked):
        if checked:
            self.body1 = Body(self.body1_mass.value(),self.body1_hcap_value.value(),self.body1_slider.value())
            self.body2 = Body(self.body2_mass.value(), self.body2_hcap_value.value(), self.body2_slider.value())
            self.time = 0
            self.time_history = []
            self.body1_temp_history = []
            self.body2_temp_history = []
            self.timer.start(10)
        else:
            self.timer.stop()

    def timer_method(self):
        dt = 0.01
        sigma = self.sigma.value()
        i1 = sigma * (self.body2.temperature - self.body1.temperature)
        i2 = -i1
        q1 = i1 * dt
        q2 = i2 * dt
        t1 = self.body1.add_heat(q1)
        t2 = self.body2.add_heat(q2)
        self.body1_slider.setValue(int(t1))
        self.body2_slider.setValue(int(t2))
        self.time = self.time + dt
        self.timer_display.setText(f"{self.time:.2f}")
        self.time_history.append(self.time)
        self.body1_temp_history.append(t1)
        self.body2_temp_history.append(t2)
        #עצירה אוטומטית
        if abs(t1 - t2) < 0.1:
            self.start_button.setChecked(False)
        


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = HeatTransfer()
    window.show()
    sys.exit(app.exec())
