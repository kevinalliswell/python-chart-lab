# Legacy Notes

This folder keeps older prototypes that are still useful as reference material
but are not maintained as polished examples.

## experiment_dashboard

- `experiment_dashboard_prototype.py` was the latest full dashboard prototype
  from the original `ChartTest` folder.
- `threaded_cpu_plot_legacy.py` keeps an older QThread + PyQtGraph CPU plotting
  pattern.

Known issues:

- Some paths are hard-coded to the original desktop environment.
- The dashboard prototype mixes UI construction, data simulation, file export,
  and settings UI in one file.
- It is better treated as source material for a future refactor than as a
  ready-to-run package.
