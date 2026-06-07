"""Basic QTableView example."""

import sys

from PyQt5.QtGui import QStandardItem, QStandardItemModel
from PyQt5.QtWidgets import (
    QApplication,
    QHeaderView,
    QTableView,
    QVBoxLayout,
    QWidget,
)


class BasicTableViewDemo(QWidget):
    def __init__(self) -> None:
        super().__init__()
        self.setWindowTitle("QTableView basic example")
        self.resize(500, 300)

        model = QStandardItemModel(4, 4)
        model.setHorizontalHeaderLabels(["Title 1", "Title 2", "Title 3", "Title 4"])

        for row in range(4):
            for column in range(4):
                model.setItem(row, column, QStandardItem(f"row {row}, column {column}"))

        table = QTableView()
        table.setModel(model)
        table.horizontalHeader().setStretchLastSection(True)
        table.horizontalHeader().setSectionResizeMode(QHeaderView.Stretch)

        layout = QVBoxLayout(self)
        layout.addWidget(table)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = BasicTableViewDemo()
    window.show()
    sys.exit(app.exec_())
