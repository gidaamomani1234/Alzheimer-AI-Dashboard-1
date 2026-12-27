
import streamlit as st
import pandas as pd
import json
import os

# Project paths
PROJECT = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(PROJECT, "data")
RESULTS = os.path.join(PROJECT, "results")
FIGURES = os.path.join(PROJECT, "figures")

# Page settings
st.set_page_config(
    page_title="Alzheimer AI",
    page_icon="🧠",
    layout="wide"
)

# Styling
st.markdown("""
<style>
.main {
    background-color: #f8f9fc;
}
.block-container {
    padding-top: 2rem;
}
h1, h2, h3 {
    color: #263b63;
}
</style>
""", unsafe_allow_html=True)

# Sidebar
st.sidebar.title("🧠 Alzheimer AI")
st.sidebar.caption("Gene Expression Research Dashboard")

page = st.sidebar.radio(
    "Explore the Project",
    [
        "Project Overview",
        "Gene Expression Analysis",
        "Important Gene Identification",
        "Model Evaluation",
        "Data Visualization"
    ]
)

# Helper function
def show_figure(filename, title):
    path = os.path.join(FIGURES, filename)
    if os.path.exists(path):
        st.subheader(title)
        st.image(path, use_container_width=True)
    else:
        st.warning(f"Figure not found: {filename}")

# Load evaluation results
evaluation_path = os.path.join(RESULTS, "model_evaluation.json")

evaluation = {}
if os.path.exists(evaluation_path):
    with open(evaluation_path, "r") as file:
        evaluation = json.load(file)

# Header
st.title("🧠 Alzheimer AI")
st.caption("AI-Based Gene Expression Analysis for Alzheimer's Disease")

# Project Overview
if page == "Project Overview":

    st.header("Welcome to Alzheimer AI")

    st.write("""
    This research project uses gene expression data and machine learning
    techniques to explore patterns associated with Alzheimer's disease.
    """)

    st.subheader("📊 Dataset Overview")

    col1, col2, col3 = st.columns(3)

    col1.metric("Gene Probes", "54,675")
    col2.metric("Samples", "253")
    col3.metric("Groups", "2")

    st.divider()

    st.subheader("Dataset Information")

    st.write("**Dataset:** GSE48350")
    st.write("**Platform:** Affymetrix Human Genome U133 Plus 2.0")
    st.write("**Groups:** Alzheimer and Control")

    st.divider()

    st.subheader("🤖 Model Performance")

    metrics = [
        ("Accuracy", "Accuracy"),
        ("Precision", "Precision"),
        ("Recall", "Recall"),
        ("F1 Score", "F1 Score"),
        ("ROC-AUC", "ROC-AUC")
    ]

    columns = st.columns(5)

    for col, (label, key) in zip(columns, metrics):
        value = evaluation.get(key)
        if value is not None:
            try:
                col.metric(label, f"{float(value) * 100:.1f}%")
            except (ValueError, TypeError):
                col.metric(label, str(value))
        else:
            col.metric(label, "N/A")

    st.divider()

    st.subheader("Explore the Project")

    st.write("""
    - Gene Expression Analysis
    - Important Gene Identification
    - Model Evaluation
    - Data Visualization
    """)

    st.info(
        "Research prototype only. This application is not intended "
        "for medical diagnosis."
    )

# Gene Expression Analysis
elif page == "Gene Expression Analysis":

    st.header("Gene Expression Analysis")

    st.write("""
    This section presents gene expression patterns and comparisons
    between Alzheimer's disease and control samples.
    """)

    show_figure(
        "gene_expression_comparison.png",
        "Gene Expression Comparison"
    )

    show_figure(
        "expression_distribution.png",
        "Expression Distribution Across All Samples"
    )

# Important Gene Identification
elif page == "Important Gene Identification":

    st.header("Important Gene Identification")

    st.write("""
    The following table presents the top 20 gene probes identified
    by the Logistic Regression model.
    """)

    genes_path = os.path.join(RESULTS, "top20_important_genes.csv")

    if os.path.exists(genes_path):
        genes = pd.read_csv(genes_path)

        st.dataframe(
            genes,
            use_container_width=True,
            hide_index=True
        )

        st.caption(f"Total identified entries: {len(genes)}")

    else:
        st.warning("Gene importance file was not found.")

    show_figure(
        "top20_gene_importance.png",
        "Top 20 Important Gene Probes"
    )

# Model Evaluation
elif page == "Model Evaluation":

    st.header("Model Evaluation")

    st.write("""
    This section presents the performance metrics of the
    Logistic Regression model.
    """)

    metric_names = [
        "Accuracy",
        "Balanced Accuracy",
        "Precision",
        "Recall",
        "F1 Score",
        "ROC-AUC",
        "Cross Validation ROC-AUC"
    ]

    available = [
        (name, evaluation[name])
        for name in metric_names
        if name in evaluation
    ]

    if available:
        for start in range(0, len(available), 3):
            cols = st.columns(3)

            for col, (name, value) in zip(
                cols, available[start:start + 3]
            ):
                try:
                    col.metric(name, f"{float(value):.3f}")
                except (ValueError, TypeError):
                    col.metric(name, str(value))
    else:
        st.warning("Evaluation metrics are not available.")

    st.divider()

    show_figure(
        "confusion_matrix.png",
        "Confusion Matrix"
    )

    show_figure(
        "roc_curve.png",
        "ROC Curve"
    )

# Data Visualization
elif page == "Data Visualization":

    st.header("Data Visualization")

    st.write("""
    Explore the visual results generated during the research analysis.
    """)

    show_figure(
        "top20_gene_importance.png",
        "Important Gene Probes"
    )

    show_figure(
        "gene_expression_comparison.png",
        "Gene Expression Comparison"
    )

    show_figure(
        "expression_distribution.png",
        "Expression Distribution"
    )

    show_figure(
        "confusion_matrix.png",
        "Confusion Matrix"
    )

    show_figure(
        "roc_curve.png",
        "ROC Curve"
    )

st.sidebar.divider()
st.sidebar.caption("Alzheimer AI | Graduation Research Project")

