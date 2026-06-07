"""Realtime QtChart line chart backed by SQLite.

The demo creates a local SQLite database if it does not exist, seeds it with
sample network-speed data, then appends one synthetic point every two seconds.
"""

import random
import sqlite3
import sys
from datetime import datetime
from pathlib import Path

from PyQt5.QtChart import QChart, QChartView, QDateTimeAxis, QSplineSeries, QValueAxis
from PyQt5.QtCore import QDateTime, Qt, QTimer
from PyQt5.QtGui import QPainter
from PyQt5.QtWidgets import QApplication


DATABASE_PATH = Path(__file__).with_name("netdata_demo.db")


class RealtimeSqliteChart(QChartView):
    def __init__(self) -> None:
        super().__init__()
        self.connection = sqlite3.connect(DATABASE_PATH)
        self._ensure_database()

        self.window_minutes = 20
        self.default_max_speed = 300

        self.resize(1200, 500)
        self.setRenderHint(QPainter.Antialiasing)

        self._build_chart()

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.draw_line)
        self.timer.start(2000)
        self.draw_line()

    def _ensure_database(self) -> None:
        self.connection.execute(
            """
            CREATE TABLE IF NOT EXISTS t1 (
                time TEXT PRIMARY KEY,
                downdata REAL NOT NULL,
                uploaddata REAL NOT NULL
            )
            """
        )
        self.connection.commit()

    def _build_chart(self) -> None:
        chart = QChart()
        chart.setTitle("Realtime network speed from SQLite")

        self.download_series = QSplineSeries()
        self.download_series.setName("Download")
        self.upload_series = QSplineSeries()
        self.upload_series.setName("Upload")

        chart.addSeries(self.download_series)
        chart.addSeries(self.upload_series)

        self.axis_x = QDateTimeAxis()
        self.axis_x.setFormat("hh:mm:ss")
        self.axis_x.setTickCount(8)
        self.axis_x.setTitleText("Time")

        self.axis_y = QValueAxis()
        self.axis_y.setRange(0, self.default_max_speed)
        self.axis_y.setTickCount(10)
        self.axis_y.setTitleText("Speed / Mbps")
        self.axis_y.setGridLineVisible(True)

        chart.addAxis(self.axis_x, Qt.AlignBottom)
        chart.addAxis(self.axis_y, Qt.AlignLeft)

        self.download_series.attachAxis(self.axis_x)
        self.download_series.attachAxis(self.axis_y)
        self.upload_series.attachAxis(self.axis_x)
        self.upload_series.attachAxis(self.axis_y)

        self.setChart(chart)

    def _append_synthetic_row(self) -> None:
        now = datetime.now().replace(microsecond=0)
        self.connection.execute(
            "INSERT OR REPLACE INTO t1(time, downdata, uploaddata) VALUES (?, ?, ?)",
            (
                now.strftime("%Y-%m-%d %H:%M:%S"),
                random.uniform(50, 240),
                random.uniform(10, 90),
            ),
        )
        self.connection.commit()

    def _recent_rows(self) -> list[tuple[str, float, float]]:
        return list(
            self.connection.execute(
                """
                SELECT time, downdata, uploaddata
                FROM t1
                WHERE time > datetime('now', ?, 'localtime')
                ORDER BY time
                """,
                (f"-{self.window_minutes} minutes",),
            )
        )

    def draw_line(self) -> None:
        self._append_synthetic_row()
        rows = self._recent_rows()
        if not rows:
            return

        self.download_series.clear()
        self.upload_series.clear()

        max_speed = self.default_max_speed
        for time_text, download, upload in rows:
            dt = datetime.strptime(time_text, "%Y-%m-%d %H:%M:%S")
            timestamp_ms = int(dt.timestamp() * 1000)
            self.download_series.append(timestamp_ms, download)
            self.upload_series.append(timestamp_ms, upload)
            max_speed = max(max_speed, download, upload)

        now = QDateTime.currentDateTime()
        self.axis_x.setMin(now.addSecs(-self.window_minutes * 60))
        self.axis_x.setMax(now)
        self.axis_y.setMax(max_speed * 1.2)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    view = RealtimeSqliteChart()
    view.show()
    sys.exit(app.exec_())
