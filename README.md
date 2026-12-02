# Dashboard-Development-
Interactive Breast Cancer Dataset Dashboard using Python Dash and Plotly

COMPANY: CODTECH IT SOLUTIONS

NAME: ANUSHA ASHOK SANNINGAPPANAVAR

INTERN ID: CITS7383

DOMAIN: DATA ANALYTICS

DURATION: 8 WEEKS

MENTOR: NEELA SANTOSH

**ABSTRACT:**
This project presents an interactive dashboard for exploring the Breast Cancer Wisconsin Diagnostic dataset. Developed 
using Python Dash and Plotly, it allows users to filter samples by diagnosis, compare selected features, inspect relationships 
between measurements, view average values, and explore a dataset preview. Summary cards and automatically updated 
insights support exploratory data analysis.

**OBJECTIVES:**
• Create an interactive dashboard using Python Dash and Plotly. 
• Visualize benign and malignant sample distribution. 
• Compare numerical features between diagnosis groups. 
• Explore relationships between two selected features. 
• Display summary cards, descriptive insights and a dataset preview.

**TOOLS AND TECHNOLOGIES USED:**
• Python was used for programming
• Pandas for tabular data handling
• scikit-learn for loading the sample dataset
• Dash for the interactive web application
• Plotly Express for interactive visualizations

**METHODOLOGY:**
1) Dataset loading: load_breast_cancer() loads the dataset, which is converted into a Pandas DataFrame. Numeric target 
values are converted into readable diagnosis labels. 
2) Diagnosis filter: A dropdown allows the user to display all samples, benign samples only, or malignant samples only. 
3) KPI cards: Four cards update with the selected filter: displayed sample count, benign count, malignant count and malignant 
proportion. 
4) Diagnosis distribution: A bar chart displays the number of samples in each diagnosis category. 
5) Feature comparison: A dropdown controls a box plot comparing the selected measurement across diagnosis groups. 
6) Feature relationship: Two dropdowns select X and Y variables for a scatter plot; hovering over points shows the sample 
identifier. 
7) Average feature values: A bar chart compares the selected feature's average between diagnosis groups. 
8) Actionable insights: Text summaries update with sample counts and comparative feature averages. 
9) Dataset preview: A sortable and filterable table displays selected columns from the dataset.

**DASHBOARD VISUALIZATIONS:**
<img width="448" height="450" alt="average-mean-area-by-diagnosis" src="https://github.com/user-attachments/assets/5c2b6546-6d13-47dc-9ace-2ac6eee5f735" />
<img width="448" height="450" alt="mean-area-by-diagnosis" src="https://github.com/user-attachments/assets/50f956a5-bdc0-4192-b223-69326a75f07c" />
<img width="448" height="450" alt="mean-area-versus-mean-area" src="https://github.com/user-attachments/assets/0f32c6f3-25de-4ad1-96c1-ba22209ac70d" />
<img width="448" height="450" alt="samples-by-diagnosis" src="https://github.com/user-attachments/assets/29fac176-135d-4729-9bd5-aec2df77b1b9" />

**OUTPUT AND DELIVERABLES:** The project includes CODTECH_Task3_Dashboard.py, the exported breast_cancer_dashboard_dataset.csv file, and a locally 
running interactive dashboard at http://127.0.0.1:8050 while the application is active. Plotly charts can be downloaded as 
PNG images using the camera icon in each chart toolbar.

**LIMITATIONS:** 
• The dataset is a benchmark dataset and may not represent every clinical population. 
• The displayed patterns are descriptive associations and do not establish causation. 
• The dashboard runs locally and is not a publicly hosted website. 
• This educational dashboard must not be used for medical diagnosis or treatment decisions.

**REFERENCES:** 
1. Wolberg, W. H., Street, W. N., and Mangasarian, O. L. Breast Cancer Wisconsin (Diagnostic) Data Set. UCI Machine 
Learning Repository. 
2. Pedregosa, F., et al. (2011). Scikit-learn: Machine Learning in Python. Journal of Machine Learning Research, 12, 2825
2830. 
3. Plotly Technologies Inc. Plotly Python Graphing Library documentation. 
4. Plotly Technologies Inc. Dash documentation: interactive Python web applications. 
5. The pandas development team. pandas documentation. 







