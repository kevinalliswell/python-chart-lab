# Python Chart Lab

Python Chart Lab is a small collection of charting experiments and desktop
visualization demos. It keeps useful chart prototypes in runnable examples and
preserves older experiment-dashboard code in `legacy/` for reference.

## What's Inside

- `examples/pyqtgraph/` - PyQtGraph desktop charts, including static waveforms,
  animated signals, scrolling data, and realtime CPU usage.
- `examples/qtchart/` - QtChart examples, including a realtime SQLite-backed
  line chart.
- `examples/pyecharts/` - pyecharts examples that render interactive HTML charts.
- `examples/tables/` - small Qt table/view examples used alongside chart UIs.
- `legacy/experiment_dashboard/` - older experimental dashboard prototypes kept
  as historical reference.
- `assets/images/` - image assets from the original experiments.

## Setup

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

## Run Examples

```powershell
python examples\pyqtgraph\static_sine_wave.py
python examples\pyqtgraph\animated_waveform.py
python examples\pyqtgraph\realtime_cpu_usage.py
python examples\pyqtgraph\scrolling_random_signal.py
python examples\qtchart\realtime_sqlite_line_chart.py
python examples\pyecharts\basic_line_chart.py
python examples\pyecharts\gradient_line_chart.py
python examples\tables\qtableview_basic.py
```

The pyecharts scripts generate HTML files in `examples/pyecharts/`.

## Notes

This repository was cleaned up from an older loose script folder named
`ChartTest`. Noisy IDE/cache files, duplicated versions, and one-off filesystem
tests were left out. The large experiment-dashboard prototype is still useful as
design/reference material, but it has hard-coded paths and is not treated as a
production-ready app.
