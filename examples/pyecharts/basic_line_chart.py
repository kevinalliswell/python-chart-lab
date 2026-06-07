"""Generate a basic pyecharts line chart as HTML."""

from pathlib import Path

import pyecharts.options as opts
from pyecharts.charts import Line


OUTPUT_PATH = Path(__file__).with_name("basic_line_chart.html")

x_data = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]
y_data = [820, 932, 901, 934, 1290, 1330, 1320]

(
    Line()
    .set_global_opts(
        title_opts=opts.TitleOpts(title="Basic Line Chart"),
        xaxis_opts=opts.AxisOpts(type_="category"),
        yaxis_opts=opts.AxisOpts(
            type_="value",
            axistick_opts=opts.AxisTickOpts(is_show=True),
            splitline_opts=opts.SplitLineOpts(is_show=True),
        ),
    )
    .add_xaxis(xaxis_data=x_data)
    .add_yaxis(
        series_name="Visits",
        y_axis=y_data,
        symbol="emptyCircle",
        is_symbol_show=True,
        label_opts=opts.LabelOpts(is_show=False),
    )
    .render(str(OUTPUT_PATH))
)

print(f"Rendered {OUTPUT_PATH}")
