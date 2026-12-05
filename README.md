# Healthcare Data Analysis for Beginners

This project teaches beginner Python data analysis with the supplied healthcare dataset. The main learning path is `healthcare_data_analysis.ipynb`, a step-by-step Jupyter notebook. The earlier Streamlit app and separate `.py` examples are also included as optional ways to study the same project.

## Project files

- `healthcare_data_analysis.ipynb` — the main beginner notebook, with comments and concept explanations.
- `datasets/healthcare_dataset_original.csv` — the supplied source data.
- `datasets/person_details.csv`, `datasets/admission_details.csv`, `datasets/other_details.csv` — three column slices from the same original rows.
- `app.py` — optional Streamlit page.
- `data_import.py`, `data_cleaning.py`, `data_insights.py` — optional examples split into small Python files.
- `requirements.txt` — the packages used by the notebook and optional app.

## Dataset notes

The source has 55,500 rows and 15 columns, no blank cells, and 534 exact duplicate rows. The three smaller files each include `source_row_id`, a technical row-position number added only to put the original row back together. It is not a patient ID and does not claim the columns are separate clinical tables. The notebook demonstrates `concat()` by stacking two sections of rows from the same source file.

The billing column includes negative values. The notebook keeps the recorded values for practice and warns against interpreting them without checking their meaning. All summaries and graphs are descriptive; they do not establish medical causes or treatment outcomes.

**Before making this repository public, confirm that the dataset is synthetic or explicitly cleared for public sharing. It includes names together with health-related details. If it may describe real people, do not publish the original or split CSV files publicly.**

## Open and run the notebook in VS Code on Windows

1. Install Python 3.10 or newer and VS Code.
2. In VS Code, install the **Python** and **Jupyter** extensions.
3. Choose **File → Open Folder** and open this project folder.
4. Open **Terminal → New Terminal** and run these commands one at a time in PowerShell:

   ```powershell
   py -m venv .venv
   .venv\Scripts\Activate.ps1
   python -m pip install -r requirements.txt
   ```

5. Open `healthcare_data_analysis.ipynb`. If asked, select the Python interpreter in this project's `.venv` folder as the notebook kernel.
6. Choose **Run All** to run every notebook cell. You can also run one cell at a time with the play button beside it.
7. Press **Ctrl+S** to save the notebook after it runs. Saved tables and graphs can then appear when GitHub displays the notebook.

If PowerShell blocks environment activation, run this once in the same terminal, then activate again:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.venv\Scripts\Activate.ps1
```

## Push the project to GitHub

To share the notebook and get a public link:

1. Sign in to GitHub and create a **new empty repository**. Do not add a README, license, or `.gitignore` there; this folder already has those files.
2. In VS Code, open the project folder and choose **Terminal → New Terminal**.
3. Run the following commands one at a time. Replace `YOUR-USERNAME` with your GitHub username and use the repository name you created.

   ```powershell
   git init -b main
   git add .
   git commit -m "Add beginner healthcare analysis notebook"
   git remote add origin https://github.com/YOUR-USERNAME/healthcare-data-analysis-beginner.git
   git push -u origin main
   ```

4. If Git asks who made the commit, set your name and email once:

   ```powershell
   git config --global user.name "Your Name"
   git config --global user.email "your-github-email@example.com"
   ```

5. GitHub may open a browser window to sign you in. When the push finishes, your repository address will be:

   `https://github.com/YOUR-USERNAME/healthcare-data-analysis-beginner`

Use that repository page as the project link on LinkedIn. GitHub renders `.ipynb` notebooks as a readable, static page; viewers can inspect the code and any saved outputs but do not run it there.

## Give people a launch-and-run link

For an interactive browser session, Binder can open the notebook from a public GitHub repository. After the push succeeds, replace the username and repository name in this template:

`https://mybinder.org/v2/gh/YOUR-USERNAME/healthcare-data-analysis-beginner/HEAD?urlpath=lab/tree/healthcare_data_analysis.ipynb`

The first Binder launch may take several minutes while it builds the environment. Share the GitHub link as the project page and the Binder link when you want people to try running the notebook. Binder requires a public repository and the packages listed in `requirements.txt`.

## Concepts in the notebook

The notebook demonstrates `head()`, `info()`, `describe()`, `loc`, `iloc`, `value_counts()`, `min()`, `max()`, `median()`, `mean()`, missing values, duplicates, `groupby()`, `merge()`, `concat()`, Matplotlib, and Seaborn.


