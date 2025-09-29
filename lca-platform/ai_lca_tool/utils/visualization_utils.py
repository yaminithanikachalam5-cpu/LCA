"""
Utilities to build simple plots (matplotlib / plotly).
We avoid specifying colors; leave styling minimal.
"""
import matplotlib.pyplot as plt
import io
import base64
import pandas as pd

def bar_plot_to_base64(series: pd.Series, title=""):
    fig, ax = plt.subplots()
    series.plot(kind="bar", ax=ax)
    ax.set_title(title)
    ax.set_xlabel("")
    ax.set_ylabel("")
    buf = io.BytesIO()
    fig.tight_layout()
    fig.savefig(buf, format="png")
    plt.close(fig)
    buf.seek(0)
    img_b64 = base64.b64encode(buf.read()).decode("utf-8")
    return "data:image/png;base64," + img_b64
