# 📊 AI CSV Data Analyst using LangGraph

A beginner-friendly project that demonstrates how to build a data analytics workflow using **LangGraph**. The application loads a CSV dataset, analyzes it, automatically selects a visualization, generates charts, and provides summary statistics.

---

## 🚀 Features

- 📂 Load CSV datasets
- 📈 Analyze dataset structure
- 📊 Generate dataset summary
- 🤖 Automatically choose a chart type
- 📉 Generate data visualizations
- 📋 Display descriptive statistics
- 🔄 Workflow orchestration using LangGraph

---

## 🛠 Tech Stack

- Python 3.10+
- LangGraph
- Pandas
- Matplotlib

---

## 📁 Project Structure

```
csv_langgraph_ai/
│
├── main.py
├── README.md
├── requirements.txt
│
├── datasets/
│   └── sales.csv
│
└── outputs/
    └── chart.png
```

---

## ⚙ Workflow

```
                 START
                   │
                   ▼
            Load CSV Dataset
                   │
                   ▼
          Analyze Dataset Summary
                   │
                   ▼
      Decide Best Visualization
                   │
                   ▼
          Generate Chart
                   │
                   ▼
         Generate Statistics
                   │
                   ▼
                  END
```

---

## 🔷 LangGraph Workflow

```
          ┌──────────────┐
          │    START     │
          └──────┬───────┘
                 │
                 ▼
        Load CSV Dataset
                 │
                 ▼
       Generate Summary
                 │
                 ▼
    Visualization Decision
                 │
                 ▼
        Generate Chart
                 │
                 ▼
       Generate Insights
                 │
                 ▼
               END
```

---

## 📂 Input Dataset

Place your CSV file inside:

```
datasets/
    sales.csv
```

Example columns:

| Order ID | Category | Sales | Profit | Region |
|----------|----------|-------:|--------:|--------|
| CA-2019-1001 | Furniture | 250 | 40 | West |
| CA-2019-1002 | Technology | 1200 | 320 | East |

---

## 📦 Installation

Clone the repository

```bash
git clone https://github.com/yourusername/csv_langgraph_ai.git
```

Move into the project

```bash
cd csv_langgraph_ai
```

Create a virtual environment

### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

### Linux/macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## ▶ Running the Project

```bash
python main.py
```

---

## 📊 Example Output

Console Output

```
Loading CSV...

Generating Summary...

Rows : 9994
Columns : 21

Selecting Chart...

Selected : Bar Chart

Generating Chart...

Chart saved successfully.

Generating Insights...

Workflow Completed Successfully!
```

Generated visualization

```
outputs/chart.png
```

---

## 📚 Concepts Demonstrated

This project demonstrates:

- LangGraph StateGraph
- Graph Nodes
- Graph Edges
- Workflow Execution
- State Management
- CSV Processing
- Data Analysis using Pandas
- Automatic Chart Selection
- Data Visualization with Matplotlib

---

## 🔮 Future Improvements

- 🤖 Integrate an LLM (OpenAI, Gemini, Ollama)
- 💬 Natural language querying of datasets
- 📈 Interactive Plotly visualizations
- 📊 Correlation heatmaps
- 📄 PDF report generation
- 🌐 Streamlit web application
- 📂 Excel (.xlsx) support
- 🧠 Multi-Agent LangGraph workflow
- 📉 Predictive analytics with Machine Learning

---

## 📷 Sample Workflow

```
User
 │
 ▼
Upload CSV
 │
 ▼
Load Dataset
 │
 ▼
Analyze Dataset
 │
 ▼
Select Chart
 │
 ▼
Generate Visualization
 │
 ▼
Generate Insights
 │
 ▼
Display Results
```

---

## 📌 Learning Outcomes

By completing this project, you will understand:

- How LangGraph manages AI workflows
- How to define nodes and edges
- State sharing between nodes
- Automated data analysis pipelines
- Data visualization techniques
- Building modular AI applications

---

## 🤝 Contributing

Contributions are welcome!

1. Fork the repository
2. Create a new branch

```bash
git checkout -b feature-name
```

3. Commit your changes

```bash
git commit -m "Added new feature"
```

4. Push to GitHub

```bash
git push origin feature-name
```

5. Open a Pull Request

---

## 📄 License

This project is licensed under the MIT License.

---

## 👨‍💻 Author

**Your Name**

- GitHub: https://github.com/yourusername
- LinkedIn: https://linkedin.com/in/yourprofile

---

⭐ If you found this project useful, consider giving it a **star** on GitHub!