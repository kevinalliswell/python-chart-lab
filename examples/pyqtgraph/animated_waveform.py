"""Animated sine/cosine waveform rendered with PyQtGraph."""

import sys

import numpy as np
import pyqtgraph as pg
from PyQt5.QtCore import QTimer
from PyQt5.QtWidgets import (
    QApplication,
    QFrame,
    QGridLayout,
    QLabel,
    QPushButton,
    QVBoxLayout,
    QWidget,
)


class AnimatedWaveformDemo(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Animated waveform")
        self.resize(640, 480)

        self.phase_degrees = 0
        self.timer = QTimer(self)
        self.timer.timeout.connect(self.update_plot)

        layout = QGridLayout(self)
        self.frame = QFrame(self)
        self.frame.setFrameShape(QFrame.Panel)
        self.frame.setFrameShadow(QFrame.Plain)
        self.frame.setLineWidth(1)

        label = QLabel("Sine and cosine")
        start_button = QPushButton("Start")
        start_button.clicked.connect(self.start_animation)

        layout.addWidget(self.frame, 0, 0, 1, 2)
        layout.addWidget(label, 1, 0)
        layout.addWidget(start_button, 1, 1)

        self._build_plot()

    def _build_plot(self) -> None:
        plot_layout = QVBoxLayout(self.frame)
        canvas = pg.GraphicsLayoutWidget(self.frame)
        plot_layout.addWidget(canvas)

        plot = canvas.addPlot(title="y1 = sin(x), y2 = cos(x)")
        plot.showGrid(x=True, y=True)
        plot.setLabel(axis="left", text="Amplitude / V")
        plot.setLabel(axis="bottom", text="Time / s")
        plot.addLegend()

        self.sine_curve = plot.plot(pen="r", name="sin")
        self.cosine_curve = plot.plot(pen="g", name="cos")

        sampling_rate = 1024.0
        sample_count = 1024
        self.t = np.arange(sample_count) / sampling_rate

    def start_animation(self) -> None:
        self.timer.start(100)

    def update_plot(self) -> None:
        self.phase_degrees += 2
        phase = self.phase_degrees * np.pi / 180.0
        self.sine_curve.setData(self.t, np.sin(8 * np.pi * self.t + phase))
        self.cosine_curve.setData(self.t, np.cos(8 * np.pi * self.t + phase))


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = AnimatedWaveformDemo()
    window.show()
    sys.exit(app.exec_())
