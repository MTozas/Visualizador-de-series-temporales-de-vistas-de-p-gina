import unittest
import time_series_visualizer
import matplotlib as mpl

class DataCleaningTestCase(unittest.TestCase):
    def test_data_cleaning(self):
        # Verificar que los datos están limpios
        self.assertTrue((time_series_visualizer.df['value'] >= time_series_visualizer.df['value'].quantile(0.025)).all())
        self.assertTrue((time_series_visualizer.df['value'] <= time_series_visualizer.df['value'].quantile(0.975)).all())


class LinePlotTestCase(unittest.TestCase):
    def test_line_plot_labels(self):
        fig = time_series_visualizer.draw_line_plot()
        ax = fig.axes[0]
        self.assertEqual(ax.get_xlabel(), "Date")
        self.assertEqual(ax.get_ylabel(), "Page Views")
        self.assertEqual(ax.get_title(), "Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
        plt = mpl.pyplot
        plt.close(fig)


class BarPlotTestCase(unittest.TestCase):
    def test_bar_plot_bars(self):
        fig = time_series_visualizer.draw_bar_plot()
        ax = fig.axes[0]
        # Debe tener 12 meses
        self.assertEqual(len(ax.get_legend().texts), 12)
        plt = mpl.pyplot
        plt.close(fig)


class BoxPlotTestCase(unittest.TestCase):
    def test_box_plot_titles(self):
        fig = time_series_visualizer.draw_box_plot()
        axes = fig.axes
        self.assertEqual(axes[0].get_title(), "Year-wise Box Plot (Trend)")
        self.assertEqual(axes[1].get_title(), "Month-wise Box Plot (Seasonality)")
        plt = mpl.pyplot
        plt.close(fig)


if __name__ == "__main__":
    unittest.main()

