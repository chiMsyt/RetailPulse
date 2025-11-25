<a name="readme-top"></a>

<div align="center">

  <!-- ASCII ART LOGO -->
  <pre>
    ____       __       _ __ ____        __           
   / __ \___  / /_____ (_) // __ \__  __/ /________   
  / /_/ / _ \/ __/ __ `/ / // /_/ / / / / / ___/ _ \  
 / _, _/  __/ /_/ /_/ / / // ____/ /_/ / (__  )  __/  
/_/ |_|\___/\__/\__,_/_/_//_/    \__,_/_/____/\___/   
                                                      
      :: Automated Sales Data Cleaning & EDA ::
  </pre>

  <h3 align="center">RetailPulse Analysis</h3>

  <p align="center">
    A Python-based Exploratory Data Analysis (EDA) pipeline that simulates, cleans, and visualizes raw sales data.
    <br />
    <a href="#usage"><strong>View Demo »</strong></a>
    ·
    <a href="#contact">Report Bug</a>
  </p>
</div>

<!-- BADGES -->
<div align="center">

[![Python](https://img.shields.io/badge/Python-3.8%2B-blue?logo=python&logoColor=white)]()
[![Pandas](https://img.shields.io/badge/Pandas-Data_Processing-150458?logo=pandas&logoColor=white)]()
[![Status](https://img.shields.io/badge/Status-Production_Ready-success)]()

</div>

<br />

## 📖 About The Project

**RetailPulse** is an automated data processing tool designed to handle the "messy" reality of business data.

In real-world scenarios, data entry is rarely perfect. Dates are misformatted, product names have typos, and null values exist. This project demonstrates the ability to:
1.  **Ingest** raw, unstructured data.
2.  **Clean** and normalize date formats and strings.
3.  **Categorize** items using string logic (e.g., identifying "iPhone" as "Electronics").
4.  **Visualize** the results for stakeholders.

*Note: This tool includes a dynamic data generator that creates a unique, randomized dataset (200+ rows) every time the script is run to simulate live data streams.*

### 🔧 Built With
*   **Python**
*   **Pandas** (Data Manipulation)
*   **Matplotlib** (Visualization)
*   **NumPy** (Numerical Logic)

---

## 🚀 Getting Started

### Prerequisites
*   Python 3.x installed
*   `pip` package manager

### Installation

1.  **Clone the repo**
    ```sh
    git clone https://github.com/chiMsyt/RetailPulse_Analysis.git
    ```
2.  **Install dependencies**
    ```sh
    pip install pandas matplotlib numpy
    ```
3.  **Run the Analysis**
    ```sh
    python main.py
    ```

---

## 📊 Key Features

### 1. Dynamic Data Mocking
The script does not use static CSVs. It uses the `random` and `datetime` libraries to generate 200 unique transaction rows with intentional "dirty data" (e.g., invalid dates, typos) to test the cleaning engine.

### 2. Intelligent Cleaning Pipeline
*   **Date Normalization:** Converts mixed formats (`2023-Jan-01`, `01/02/2023`) into standard datetime objects, rejecting invalid entries.
*   **Logic-Based Categorization:** Uses Python string matching to automatically group products (e.g., "Nike Air Max" &rarr; "Apparel") without manual tagging.

### 3. Automated Reporting
On execution, the script automatically creates an `output_reports` folder containing:
*   `cleaned_retail_data.csv` (The processed dataset)
*   `sales_visualization.png` (Bar chart of Revenue by Category)

---

## 👤 Contact

Project Link: [https://github.com/chiMsyt/RetailPulse_Analysis](https://github.com/chiMsyt/RetailPulse_Analysis)