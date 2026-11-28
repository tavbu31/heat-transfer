import os
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg
from matplotlib.figure import Figure
from PySide6.QtWidgets import (
    QComboBox,
    QHBoxLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class GraphWindow(QWidget):
    def __init__(self, main_window=None):
        super().__init__()
        self.main_window = main_window
        self.setupUI()

    def setupUI(self):
        self.setWindowTitle("Temperature Graphs")
        self.setStyleSheet(
            """
            QWidget {
                color: #111111;
                background-color: #eeeeee;
                font-size: 13px;
            }
            QComboBox {
                color: #111111;
                background-color: #ffffff;
                border: 1px solid #a6a6a6;
                border-radius: 6px;
                padding: 6px 10px;
            }
            QPushButton {
                color: #111111;
                background-color: #ffffff;
                border: 1px solid #a6a6a6;
                border-radius: 6px;
                padding: 7px 12px;
            }
            QComboBox QAbstractItemView {
                color: #111111;
                background-color: #ffffff;
                selection-background-color: #b7d9f2;
            }
            """
        )

        self.figure = Figure(facecolor="#eeeeee")
        self.ax = self.figure.add_subplot(111)
        self.ax.set_facecolor("#ffffff")
        self.ax.set_xlabel("Time (s)", color="#111111")
        self.ax.set_ylabel("Temperature (°C)", color="#111111")
        self.ax.tick_params(axis="both", colors="#333333")
        for spine in self.ax.spines.values():
            spine.set_color("#888888")

        self.canvas = FigureCanvasQTAgg(self.figure)
        self.canvas.setStyleSheet("background-color: #eeeeee;")

        body_label = QLabel("Select Body:")
        self.body_combo = QComboBox()
        self.body_combo.addItems(["Body 1", "Body 2"])

        body_selection_layout = QHBoxLayout()
        body_selection_layout.addWidget(body_label)
        body_selection_layout.addWidget(self.body_combo)

        self.draw_button = QPushButton("Draw")
        self.clear_button = QPushButton("Clear")
        self.export_button = QPushButton("Export CSV")

        buttons_layout = QHBoxLayout()
        buttons_layout.addWidget(self.draw_button)
        buttons_layout.addWidget(self.clear_button)
        buttons_layout.addWidget(self.export_button)

        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(12, 12, 12, 12)
        main_layout.addWidget(self.canvas)
        main_layout.addLayout(body_selection_layout)
        main_layout.addLayout(buttons_layout)
        self.setLayout(main_layout)

    
        self.draw_button.clicked.connect(self.draw_graph)
        self.clear_button.clicked.connect(self.clear_graph)
        self.export_button.clicked.connect(self.export_csv)

    def draw_graph(self):
        times = self.main_window.time_history
        if self.body_combo.currentText() == "Body 1":
            temps = self.main_window.body1_temp_history
        else:
            temps = self.main_window.body2_temp_history
        self.ax.plot(times, temps, label=self.body_combo.currentText())
        self.ax.legend()
        self.canvas.draw()

    def clear_graph(self):
        self.ax.clear()
        self.ax.set_facecolor("#ffffff")
        self.ax.set_xlabel("Time (s)", color="#111111")
        self.ax.set_ylabel("Temperature (°C)", color="#111111")
        self.ax.tick_params(axis="both", colors="#333333")
        for spine in self.ax.spines.values():
            spine.set_color("#888888")
        self.canvas.draw()

    def export_csv(self):
        times = self.main_window.time_history
        t1 = self.main_window.body1_temp_history
        t2 = self.main_window.body2_temp_history
        with open("results.csv", "w") as f:
            f.write("Time (s),T1 (°C),T2 (°C)\n")
            for i in range(len(times)):
                f.write(f"{times[i]},{t1[i]},{t2[i]}\n")
        os.startfile("results.csv")

        