"""Scrolling random signal rendered with PyQtGraph."""

import numpy as np
import pyqtgraph as pg
from pyqtgraph.Qt import QtCore, QtWidgets


class ScrollingRandomSignalDemo:
    def __init__(self) -> None:
        self.app = QtWidgets.QApplication([])
        self.window = pg.GraphicsLayoutWidget(show=True)
        self.window.setWindowTitle("Scrolling random signal")

        self.plot = self.window.addPlot()
        self.plot.setClipToView(True)
        self.plot.showGrid(x=True, y=True)

        self.curve = self.plot.plot(pen="y")
        self.data = np.empty(128)
        self.pointer = 0

        self.timer = QtCore.QTimer()
        self.timer.timeout.connect(self.update)
        self.timer.start(50)

    def update(self) -> None:
        self.data[self.pointer] = np.random.normal()
        self.pointer += 1

        if self.pointer >= self.data.shape[0]:
            previous = self.data
            self.data = np.empty(previous.shape[0] * 2)
            self.data[: previous.shape[0]] = previous

        self.curve.setData(self.data[: self.pointer])

    def run(self) -> None:
        self.app.exec_()


if __name__ == "__main__":
    ScrollingRandomSignalDemo().run()
