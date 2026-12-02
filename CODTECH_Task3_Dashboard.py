"""
CODTECH Task 3 - Interactive Dashboard Development
Install: py -m pip install dash plotly pandas scikit-learn
Run:     py CODTECH_Task3_Dashboard.py
Open:    http://127.0.0.1:8050
"""
from pathlib import Path
import pandas as pd
import plotly.express as px
from dash import Dash, dcc, html, dash_table, Input, Output
from sklearn.datasets import load_breast_cancer

BASE = Path(__file__).resolve().parent
OUT = BASE / "task3_output"
OUT.mkdir(exist_ok=True)

data = load_breast_cancer()
df = pd.DataFrame(data.data, columns=data.feature_names)
df["diagnosis"] = pd.Series(data.target).map({0: "Malignant", 1: "Benign"})
df.insert(0, "sample_id", range(1, len(df) + 1))
df.to_csv(OUT / "breast_cancer_dashboard_dataset.csv", index=False)

features = ["mean radius", "mean texture", "mean perimeter", "mean area",
            "mean smoothness", "mean compactness", "mean concavity",
            "mean concave points", "mean symmetry", "mean fractal dimension"]
colors = {"Benign": "#2a9d8f", "Malignant": "#e76f51"}
app = Dash(__name__)
app.title = "CODTECH Task 3 Dashboard"

def kpi(title, value, note):
    return html.Div([
        html.Div(title, style={"color": "#52606d"}),
        html.H2(value, style={"color": "#183153", "margin": "8px 0"}),
        html.Small(note, style={"color": "#6b7280"})
    ], style={"background": "white", "padding": "16px", "borderRadius": "10px"})

app.layout = html.Div([
    html.H1("Breast Cancer Data Analysis Dashboard", style={"textAlign": "center", "color": "#183153"}),
    html.P("CODTECH Internship – Task 3 | Interactive dataset visualization and insights",
           style={"textAlign": "center", "color": "#52606d"}),
    html.Div([
        html.Label("Filter by diagnosis:", style={"fontWeight": "bold"}),
        dcc.Dropdown(
            id="diagnosis-filter",
            options=[{"label": x, "value": x} for x in ["All", "Benign", "Malignant"]],
            value="All", clearable=False, style={"maxWidth": "360px"}
        )
    ], style={"background": "white", "padding": "16px", "borderRadius": "10px"}),
    html.Div(id="kpis", style={"display": "grid", "gridTemplateColumns": "repeat(auto-fit,minmax(190px,1fr))", "gap": "12px", "margin": "16px 0"}),
    html.Div([
        html.Div([html.H3("Diagnosis Distribution"), dcc.Graph(id="diagnosis-chart")],
                 style={"background": "white", "padding": "12px", "borderRadius": "10px"}),
        html.Div([html.H3("Feature Comparison"),
                  dcc.Dropdown(id="feature-select", options=[{"label": f, "value": f} for f in features], value="mean radius", clearable=False),
                  dcc.Graph(id="feature-chart")],
                 style={"background": "white", "padding": "12px", "borderRadius": "10px"}),
        html.Div([html.H3("Feature Relationship"),
                  html.Label("X-axis"), dcc.Dropdown(id="x-feature", options=[{"label": f, "value": f} for f in features], value="mean radius", clearable=False),
                  html.Label("Y-axis"), dcc.Dropdown(id="y-feature", options=[{"label": f, "value": f} for f in features], value="mean texture", clearable=False),
                  dcc.Graph(id="scatter-chart")],
                 style={"background": "white", "padding": "12px", "borderRadius": "10px"}),
        html.Div([html.H3("Average Feature Values"), dcc.Graph(id="average-chart")],
                 style={"background": "white", "padding": "12px", "borderRadius": "10px"})
    ], style={"display": "grid", "gridTemplateColumns": "repeat(auto-fit,minmax(360px,1fr))", "gap": "16px", "marginTop": "16px"}),
    html.Div([html.H2("Actionable Insights"), html.Div(id="insights")],
             style={"background": "white", "padding": "18px", "borderRadius": "10px", "marginTop": "16px"}),
    html.Div([html.H2("Dataset Preview"),
              dash_table.DataTable(id="data-table", page_size=8, sort_action="native", filter_action="native",
                  style_table={"overflowX": "auto"}, style_cell={"padding": "8px", "textAlign": "left"},
                  style_header={"fontWeight": "bold", "backgroundColor": "#e9eef5"})],
             style={"background": "white", "padding": "18px", "borderRadius": "10px", "marginTop": "16px"}),
    html.P("Educational data visualization only. Not a medical diagnostic tool.",
           style={"textAlign": "center", "color": "#6b7280", "marginTop": "18px"})
], style={"fontFamily": "Arial", "background": "#f4f6f9", "padding": "22px", "maxWidth": "1450px", "margin": "auto"})

@app.callback(
    Output("kpis", "children"), Output("diagnosis-chart", "figure"),
    Output("feature-chart", "figure"), Output("scatter-chart", "figure"),
    Output("average-chart", "figure"), Output("insights", "children"),
    Output("data-table", "columns"), Output("data-table", "data"),
    Input("diagnosis-filter", "value"), Input("feature-select", "value"),
    Input("x-feature", "value"), Input("y-feature", "value")
)
def update_dashboard(diagnosis, feature, x_feature, y_feature):
    d = df if diagnosis == "All" else df[df.diagnosis == diagnosis]
    n = len(d)
    benign = int((d.diagnosis == "Benign").sum())
    malignant = int((d.diagnosis == "Malignant").sum())
    pct = malignant / n * 100 if n else 0
    cards = [kpi("Samples displayed", f"{n:,}", "After diagnosis filter"),
             kpi("Benign samples", f"{benign:,}", "Labelled benign"),
             kpi("Malignant samples", f"{malignant:,}", "Labelled malignant"),
             kpi("Malignant proportion", f"{pct:.1f}%", "Of current selection")]

    counts = d.diagnosis.value_counts().rename_axis("Diagnosis").reset_index(name="Samples")
    fig1 = px.bar(counts, x="Diagnosis", y="Samples", color="Diagnosis",
                  color_discrete_map=colors, text="Samples", title="Samples by diagnosis")
    fig1.update_layout(template="plotly_white", showlegend=False)

    fig2 = px.box(d, x="diagnosis", y=feature, color="diagnosis",
                  color_discrete_map=colors, points="outliers", title=f"{feature} by diagnosis")
    fig2.update_layout(template="plotly_white", showlegend=False)

    fig3 = px.scatter(d, x=x_feature, y=y_feature, color="diagnosis",
                      color_discrete_map=colors, hover_data=["sample_id"],
                      title=f"{y_feature} versus {x_feature}")
    fig3.update_layout(template="plotly_white")

    avg = d.groupby("diagnosis")[feature].mean().reset_index()
    fig4 = px.bar(avg, x="diagnosis", y=feature, color="diagnosis",
                  color_discrete_map=colors, text_auto=".2f", title=f"Average {feature} by diagnosis")
    fig4.update_layout(template="plotly_white", showlegend=False)

    messages = [html.Li(f"The current view contains {n} samples: {benign} benign and {malignant} malignant.")]
    if len(avg) == 2:
        vals = avg.set_index("diagnosis")[feature]
        relation = "higher" if vals["Malignant"] > vals["Benign"] else "lower"
        messages.append(html.Li(f"Average {feature} is {relation} in the malignant group than in the benign group in this dataset."))
    messages += [
        html.Li("Use the diagnosis filter and feature selectors to explore differences between the labelled groups."),
        html.Li("For further analysis, validate patterns on independent data and examine false-negative cases. These patterns are not diagnostic rules.")
    ]
    cols = ["sample_id", "diagnosis", "mean radius", "mean texture", "mean perimeter", "mean area"]
    columns = [{"name": c.replace("_", " ").title(), "id": c} for c in cols]
    rows = d[cols].round(3).head(100).to_dict("records")
    return cards, fig1, fig2, fig3, fig4, html.Ul(messages), columns, rows

if __name__ == "__main__":
    print("Dashboard starting. Open http://127.0.0.1:8050")
    print("Press Ctrl+C in this terminal to stop.")
    app.run(debug=False, host="127.0.0.1", port=8050)
