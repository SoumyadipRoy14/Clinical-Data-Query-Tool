**# Clinical Data Query Tool**

A lightweight Streamlit-based application for querying, analyzing, and exporting data from SQLite databases.  
It helps automate report generation and data retrieval for clinical study or lab management workflows.

---

**## 🚀 Features**

- **Database Setup** – Initialize or clone SQLite databases using `database_setup.py`.
- **Query Execution** – Run predefined SQL queries from `queries.py`.
- **Data Export** – Download query results as CSV files using `download_helper.py`.
- **Interactive UI** – User-friendly Streamlit interface via `app.py`.

---

**## 🗂️ Project Structure**

Code/
├── app.py # Streamlit main app
├── database_setup.py # Database schema setup and initialization
├── download_helper.py # Data export helper functions
├── queries.py # Stored SQL queries
├── my_database.db # Sample SQLite database
├── SR_database.db # Alternate/sample database
└── pycache/ # Auto-generated cache files (ignore)

---

**## 🧰 Requirements**

- Python 3.10+
- Streamlit
- SQLite3
- Pandas

Install dependencies:
```bash
pip install streamlit pandas
```

---

**## ▶️ How to Run**

1. Clone this repository:
   ```bash
   git clone https://github.com/<your-username>/Clinical-Data-Query-Tool.git
   cd Clinical-Data-Query-Tool/CTS\ Code
   ```

2. Run the Streamlit app:
   ```bash
   streamlit run app.py
   ```

3. Access the web interface in your browser (default: http://localhost:8501).

---

**## 🧩 Customization**

- Modify SQL queries in `queries.py` as per your reporting needs.
- Add new databases by placing `.db` files in the same directory.
- Extend export formats in `download_helper.py`.

---

**## 📤 Output**

Each executed query can be downloaded as a CSV file following a predefined naming format based on the report type, e.g.:

- MD_Study_Site.csv
- MD_Clinical_Events.csv

---

**## 🧑‍💻 Author**

**Soumyadip Roy**  
Python Developer | Data Analyst

---

**## 📄 License**

This project is licensed under the MIT License.
