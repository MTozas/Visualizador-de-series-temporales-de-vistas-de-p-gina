# main.py

from time_series_visualizer import draw_line_plot, draw_bar_plot, draw_box_plot

# Generar gráfico de línea
line_fig = draw_line_plot()
line_fig.savefig("line_plot.png")

# Generar gráfico de barras
bar_fig = draw_bar_plot()
bar_fig.savefig("bar_plot.png")

# Generar boxplots
box_fig = draw_box_plot()
box_fig.savefig("box_plot.png")

print("✅ Gráficos generados correctamente: line_plot.png, bar_plot.png, box_plot.png")
