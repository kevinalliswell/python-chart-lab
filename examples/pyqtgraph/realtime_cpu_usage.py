"""Realtime CPU usage chart rendered with PyQtGraph."""

import sys
from collections import deque

import psutil
import pyqtgraph as pg
from PyQt5.QtCore import QTimer
from PyQt5.QtWidgets import QApplication, QGridLayout, QWidget


class RealtimeCpuUsageDemo(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Realtime CPU usage")
        self.resize(800, 500)

        self.max_points = 120
        self.samples = deque(maxlen=self.max_points)
        self.seconds = deque(maxlen=self.max_points)
        self.elapsed_seconds = 0

        layout = QGridLayout(self)
        self.plot = pg.PlotWidget()
        self.plot.setYRange(0, 100)
        self.plot.setLabel(axis="left", text="CPU / %")
        self.plot.setLabel(axis="bottom", text="Time / s")
        self.plot.showGrid(x=True, y=True)
        layout.addWidget(self.plot, 0, 0)

        self.curve = self.plot.plot(pen=pg.mkPen("g", width=2), symbol="o")

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_cpu_usage)
        self.timer.start(1000)

    def update_cpu_usage(self) -> None:
        self.elapsed_seconds += 1
        self.seconds.append(self.elapsed_seconds)
        self.samples.append(psutil.cpu_percent(interval=None))
        self.curve.setData(list(self.seconds), list(self.samples))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = RealtimeCpuUsageDemo()
    window.show()
    sys.exit(app.exec_())
