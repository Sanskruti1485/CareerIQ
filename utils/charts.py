import plotly.graph_objects as go
import plotly.express as px


def create_pie_chart(matched, missing):

    labels = ["Matched Skills", "Missing Skills"]

    values = [len(matched), len(missing)]

    fig = px.pie(
        values=values,
        names=labels,
        title="Skill Match Distribution",
        hole=0.45
    )

    fig.update_traces(textinfo="percent+label")

    return fig


def create_bar_chart(matched, missing):

    categories = ["Matched", "Missing"]

    values = [len(matched), len(missing)]

    fig = go.Figure()

    fig.add_bar(
        x=categories,
        y=values
    )

    fig.update_layout(
        title="Matched vs Missing Skills",
        xaxis_title="Category",
        yaxis_title="Number of Skills"
    )

    return fig