# time_series_visualizer.py

import pandas as pd

# 1. Importar datos
df = pd.read_csv("fcc-forum-pageviews.csv", parse_dates=['date'], index_col='date')

# 2. Limpiar datos: eliminar el 2.5% superior e inferior
df = df[(df['value'] >= df['value'].quantile(0.025)) & 
        (df['value'] <= df['value'].quantile(0.975))]

import matplotlib.pyplot as plt

def draw_line_plot():
    # Crear figura
    fig, ax = plt.subplots(figsize=(15,5))

    # Dibujar gráfico de líneas
    ax.plot(df.index, df['value'], color='red')

    # Título y etiquetas
    ax.set_title("Daily freeCodeCamp Forum Page Views 5/2016-12/2019")
    ax.set_xlabel("Date")
    ax.set_ylabel("Page Views")

    # Guardar la figura
    fig.savefig("line_plot.png")
    
    return fig

import seaborn as sns

def draw_bar_plot():
    # Crear una copia del DataFrame
    df_bar = df.copy()

    # Extraer año y mes
    df_bar['year'] = df_bar.index.year
    df_bar['month'] = df_bar.index.month

    # Agrupar por año y mes, calcular promedio
    df_bar_grouped = df_bar.groupby(['year', 'month'])['value'].mean().unstack()

    # Crear figura
    fig = df_bar_grouped.plot(kind='bar', figsize=(15,7)).figure

    # Título y etiquetas
    plt.xlabel("Years")
    plt.ylabel("Average Page Views")
    plt.legend(title="Months", labels=[
        "Jan", "Feb", "Mar", "Apr", "May", "Jun", 
        "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"
    ])

    # Guardar figura
    fig.savefig("bar_plot.png")

    return fig

def draw_box_plot():
    # Crear copia del DataFrame
    df_box = df.copy().reset_index()

    # Extraer año y nombre del mes
    df_box['year'] = df_box['date'].dt.year
    df_box['month'] = df_box['date'].dt.strftime('%b')

    # Ordenar los meses en el orden correcto
    month_order = ["Jan", "Feb", "Mar", "Apr", "May", "Jun",
                   "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]

    # Crear figura con 2 subplots
    fig, axes = plt.subplots(1, 2, figsize=(15, 6))

    # Gráfico 1: Boxplot por año (tendencia)
    sns.boxplot(x="year", y="value", data=df_box, ax=axes[0])
    axes[0].set_title("Year-wise Box Plot (Trend)")
    axes[0].set_xlabel("Year")
    axes[0].set_ylabel("Page Views")

    # Gráfico 2: Boxplot por mes (estacionalidad)
    sns.boxplot(x="month", y="value", data=df_box, order=month_order, ax=axes[1])
    axes[1].set_title("Month-wise Box Plot (Seasonality)")
    axes[1].set_xlabel("Month")
    axes[1].set_ylabel("Page Views")

    # Guardar figura
    fig.savefig("box_plot.png")

    return fig
