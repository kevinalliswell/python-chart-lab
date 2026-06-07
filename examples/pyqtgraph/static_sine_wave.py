"""Static sine wave rendered with PyQtGraph."""

import sys

import numpy as np
import pyqtgraph as pg
from PyQt5.QtWidgets import QApplication, QFrame, QGridLayout, QVBoxLayout, QWidget


class StaticSineWaveDemo(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("Static sine wave")
        self.resize(1000, 800)

        layout = QGridLayout(self)
        frame = QFrame(self)
        frame.setFrameShape(QFrame.Panel)
        frame.setFrameShadow(QFrame.Plain)
        frame.setLineWidth(2)
        layout.addWidget(frame, 0, 0)

        plot_layout = QVBoxLayout(frame)
        canvas = pg.GraphicsLayoutWidget(frame)
        plot_layout.addWidget(canvas)

        plot = canvas.addPlot(title="y = sin(x)")
        plot.showGrid(x=True, y=True)
        plot.setLabel(axis="left", text="Amplitude / V")
        plot.setLabel(axis="bottom", text="Time / s")
        plot.addLegend()

        sampling_rate = 1024.0
        sample_count = 1024
        t = np.arange(sample_count) / sampling_rate
        y = np.sin(8 * np.pi * t)

        plot.plot(t, y, pen=pg.mkPen("r", width=2), name="sin")


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = StaticSineWaveDemo()
    window.show()
    sys.exit(app.exec_())
