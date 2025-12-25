from turtle import color
import plotly.express as px
import pandas as pd


def bar_sorted(df, x, y, title):
    d = df.sort_values(y, ascending = False)
    fig = px.bar(d, x = x, y = y, title = title)
    fig.update_layout(title={"x":0.9})
    fig.update_xaxes(title_text=x)
    fig.update_yaxes(title_text=y)
    return fig

def time_line(df, x, y, title):
    d = df.sort_values(y, ascending=False)
    fig = px.line(d, x=x, y=y, title=title)
    fig.update_layout(title={"x":0.9})
    fig.update_xaxes(title_text=x)
    fig.update_yaxes(title_text=y)
    return fig

def histogram_chart(df, x, nbins, title):
    fig = px.histogram(df, x = x, nbins = nbins, title = title)
    fig.update_layout(title={"x":0.9})
    fig.update_xaxes(title_text=x)
    fig.update_yaxes(title_text=nbins)
    return fig

def save_fig(fig, path, scale=2):
    path.parent.mkdir(parents=True, exist_ok=True)
    fig.write_image(str(path), scale = scale)