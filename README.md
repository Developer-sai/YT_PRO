# YouTube Video Virality Prediction Analysis

## 📌 Project Overview
The objective of this project is to develop a robust, data-driven analytical system capable of predicting the probability of a YouTube video becoming "viral." By leveraging a large-scale dataset of **1 million global trending records**, the system integrates Machine Learning and Natural Language Processing (NLP) to identify engagement patterns, temporal significance, and the impact of textual metadata on audience reach.

## 👥 Student Team
*   Chandana Kumar Poli
*   Bhavita Thummunuru
*   Sai
*   Ashritha Katta

**Institution**: MSCAIJAN26I  
**Assignment**: Terminal Project Assessment

---

## 📂 Project Structure
The project is organized into a professional directory structure to ensure clarity and scalability:

```text
PAI_Final_Pro/
├── PAI_PRO_YT.ipynb      # Final Integrated Project Notebook
├── README.md             # Project Documentation (You are here)
├── data/                 # Data Warehouse
│   ├── youtube_trending_1m_cleaned.csv  # Raw Source (1M Records)
│   ├── cleaned_youtube_channels.csv     # Channel Metadata
│   └── youtube_virality.db              # SQLite Analytical Database
├── scripts/              # Source Scripts
│   └── data_cleaning.py  # Standalone Data Preparation Logic
└── docs/                 # Assignment Documentation
    └── PR+PR.txt         # Project Requirements & Guidelines
```

---

## 🛠️ Methodology & Technical Features

### 1. Data Engineering (SQLite Integration)
To handle the high velocity and volume of the **1.9GB dataset**, the system utilizes a **Database-First ETL pipeline**. All raw CSV records are programmatically ingested into a **SQLite database (`youtube_virality.db`)** using chunked processing, ensuring memory efficiency and relational data integrity.

### 2. Analytical Feature Engineering
Beyond raw counts, the project engineers specific "engagement ratios" that provide a deeper insight into audience behavior:
*   **Like-to-View Ratio**: Measures pure content approval.
*   **Comment-to-View Ratio**: Measures audience interaction depth.
*   **Temporal Features**: Extraction of publication hour and day of the week to analyze "Golden Time" upload windows.

### 3. Natural Language Processing (NLP)
The project treats video titles as high-dimensional textual data:
*   **Cleaning**: Removal of noise, special characters, and non-alphabetic tokens.
*   **Lemmatization**: Reducing words to their linguistic roots.
*   **TF-IDF Vectorization**: Quantifying word importance to identify terms highly correlated with viral performance.

### 4. Predictive Modeling
The system employs a supervised learning approach, defining "Virality" as the **top 5% of global view counts**.
*   **Logistic Regression**: Used for its high interpretability and efficiency.
*   **Random Forest**: Employed to capture non-linear relationships and feature importance.
*   **Metrics**: Evaluation via Accuracy, Precision-Recall, and ROC-AUC scores.

---

## 🚀 Installation & Usage

### Prerequisites
*   Python 3.8 or higher.
*   Required libraries: `pandas`, `numpy`, `matplotlib`, `seaborn`, `nltk`, `scikit-learn`, `sqlite3`.

### Execution Steps
1.  **Environment Setup**:
    ```bash
    pip install pandas numpy matplotlib seaborn nltk scikit-learn
    ```
2.  **Open the Project**: Launch Jupyter Notebook and open `PAI_PRO_YT.ipynb`.
3.  **Run Pipeline**: Execute all cells in order. The notebook is configured to automatically detect data in the `data/` folder.
4.  **Interactive Simulation**: The final cell in the notebook allows you to input custom title and engagement metrics to receive a real-time viral probability score.

---

## 📝 Important Notes
> [!IMPORTANT]
> **Data Governance**: The dataset cleaning logic is provided in `scripts/data_cleaning.py`. This script serves as a reference for the initial pre-processing steps applied to the global dataset before analytical ingestion.
> 
> **Database Access**: If you encounter a `Locked` error when moving the database file, please ensure all Jupyter kernels or SQL explorers are closed before restructuring the `data/` folder.

---
**Course Code**: MSCAIJAN26I | **Assessment**: Terminal Phase 
