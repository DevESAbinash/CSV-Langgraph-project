import os
from typing import TypedDict

import matplotlib.pyplot as plt
import pandas as pd
from langgraph.graph import END, StateGraph


# Lets make the State part using TypedDict.....let's GO

class GraphState(TypedDict, total=False):
    csv_path: str
    dataframe: pd.DataFrame
    summary: dict
    chart_type: str
    chart_path: str

#Now, we'll load our csv dataset

def load_csv(state: GraphState):

    csv_path = state["csv_path"]

    print("\nLoading CSV...")

    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"\nCSV file not found:\n{csv_path}")

    encodings = [
        "utf-8",
        "utf-8-sig",
        "latin1",
        "cp1252"
    ]

    df = None

    for enc in encodings:
        try:
            df = pd.read_csv(csv_path, encoding=enc)
            print(f"Loaded successfully using encoding: {enc}")
            break
        except UnicodeDecodeError:
            continue

    if df is None:
        raise Exception("Unable to read CSV with supported encodings.")

    return {
        "dataframe": df
    }




def summarize_data(state: GraphState):

    print("\nGenerating Summary...")

    df = state["dataframe"]

    summary = {
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Column Names": list(df.columns),
        "Missing Values": df.isnull().sum().to_dict(),
        "Numeric Columns": list(df.select_dtypes(include="number").columns),
        "Categorical Columns": list(df.select_dtypes(exclude="number").columns),
    }

    print("\nDataset Summary")
    print("***********************************")
    print("Rows:", summary["Rows"])
    print("Columns:", summary["Columns"])

    return {
        "summary": summary
    }


def decide_chart(state: GraphState):
    
    print("\nSelecting Chart...")

    df = state["dataframe"]

    numeric = list(df.select_dtypes(include="number").columns)
    categorical = list(df.select_dtypes(exclude="number").columns)

    if len(categorical) >= 1 and len(numeric) >= 1:
        chart = "bar"

    elif len(numeric) >= 2:
        chart = "scatter"

    else:
        chart = "line"

    print("Selected:", chart)

    return {
        "chart_type": chart
    }



# GENERATE CHART
def generate_chart(state: GraphState):

    print("\nGenerating Chart...")

    os.makedirs("outputs", exist_ok=True)

    df = state["dataframe"]
    chart = state["chart_type"]

    plt.figure(figsize=(10, 6))

    numeric = list(df.select_dtypes(include="number").columns)
    categorical = list(df.select_dtypes(exclude="number").columns)

    if chart == "bar" and categorical and numeric:

        (
            df.groupby(categorical[0])[numeric[0]]
            .mean()
            .plot(kind="bar")
        )

    elif chart == "scatter" and len(numeric) >= 2:

        plt.scatter(df[numeric[0]], df[numeric[1]])

        plt.xlabel(numeric[0])
        plt.ylabel(numeric[1])

    elif numeric:

        plt.plot(df[numeric[0]])
        plt.xlabel("Index")
        plt.ylabel(numeric[0])

    plt.title("Dataset Visualization")

    chart_path = "outputs/chart.png"

    plt.tight_layout()
    plt.savefig(chart_path)
    plt.close()

    print("Chart saved:", chart_path)

    return {
        "chart_path": chart_path
    }




def generate_insights(state: GraphState):

    print("\nGenerating Insights...\n")

    df = state["dataframe"]

    print(df.describe(include="all"))

    return {}



# Building GRAPH here...


builder = StateGraph(GraphState)

builder.add_node("load_csv_node", load_csv)
builder.add_node("summary_node", summarize_data)
builder.add_node("chart_decision_node", decide_chart)
builder.add_node("generate_chart_node", generate_chart)
builder.add_node("insights_node", generate_insights)

builder.set_entry_point("load_csv_node")

builder.add_edge("load_csv_node", "summary_node")
builder.add_edge("summary_node", "chart_decision_node")
builder.add_edge("chart_decision_node", "generate_chart_node")
builder.add_edge("generate_chart_node", "insights_node")
builder.add_edge("insights_node", END)

graph = builder.compile()


#main

if __name__ == "__main__":

    state = {
        "csv_path": "datasets/sales.csv"
    }

    result = graph.invoke(state)

    print("\n")
    print("=" * 40)
    print("Workflow Completed Successfully!")
    print("=" * 40)

    print("\nSummary:")
    print(result["summary"])

    print("\nChart saved at:")
    print(result["chart_path"])