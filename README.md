# Financial-Reporting-Automation
Automated weekly financial reporting pipeline using Python, Pandas, Watchdog and Power BI.
Automated Financial Reporting Pipeline using Python & Power BI 

OVERVIEW 

A Python-based financial reporting automation project that streamlines the processing of weekly financial CSV reports and integrates the processed data with Power BI for business intelligence and visualization.

The system monitors an input folder for new CSV files, performs data validation and cleaning, detects duplicate files, handles processing errors, and generates standardized output files for reporting.

Power BI connects to a fixed output file (Current_Week.csv), allowing the dashboard to display the latest processed week's data without changing the data source path.

BUSINESS PROBLEM 

Weekly financial reporting often involves repetitive manual activities, including importing CSV files, validating data, cleaning records, maintaining reporting files, and updating dashboards.

These activities can be time-consuming and increase the possibility of human error.

This project addresses these challenges by implementing an automated data-processing workflow that reduces repetitive manual work and improves the consistency and reliability of weekly reporting.

OBJECTIVES

Automate the processing of incoming weekly financial reports.

Validate and clean financial data before reporting.

Prevent duplicate file processing.

Implement error handling and activity logging.

TECH & TOOLS USED

-Python

Automation and processing logic

-Pandas

Data cleaning and validation

-Watchdog

Real-time folder monitoring

-Hashlib (SHA-256)

Duplicate file detection

-JSON

Processed-file tracking

-Logging

Activity and error monitoring

-Power BI

Financial reporting and visualization

-JupyterLab

Development and testing

-Windows Task Scheduler

Automatic script startup

WORKFLOW

-A new weekly CSV file is placed in the Input folder.

-Watchdog detects the newly created file.

-Python reads the CSV and validates the required columns.

-Data types are converted and text fields are cleaned.

-Missing values, invalid values, duplicate records, and inconsistent week numbers are checked.

-Previously processed files are identified using SHA-256 hashing.

-Successful processing generates a historical weekly output and updates Current_Week.csv.

-Processing activities and errors are recorded in log files.

-Power BI retrieves the latest data when the report is refreshed.


KEY FEATURES

1. Automated File Monitoring

Uses Watchdog to monitor the Input folder and automatically detect newly created CSV files.

2. Data Validation & Cleaning

Validates required columns, converts dates and numerical fields, removes surrounding whitespace from text fields, and checks for missing or invalid values.

3. Duplicate File Detection

Uses SHA-256 hashing to identify previously processed files and skip identical files.

4. Error Handling

Rejects invalid files and preserves the existing current-week output when processing fails.

5. Logging & Tracking

Maintains processing logs and a JSON registry to track successful, failed, and skipped files.

6. Automated Output Generation

Creates individual processed weekly CSV files and updates a fixed Current_Week.csv file for downstream reporting.

7. Power BI Integration

Connects the reporting dashboard to the fixed output file, allowing the latest processed weekly data to be loaded through Power BI refresh.

8. Automatic Script Startup
   Uses Windows Task Scheduler to launch the Python automation when the user logs into Windows.

POWER BI DASHBOARD

The Power BI dashboard presents the processed financial data through visualizations and key financial metrics.

Dashboard Preview 

1. Clone the repository

git clone YOUR_REPOSITORY_URL

2. Install dependencies

pip install -r requirements.txt

3. Prepare the input file

Place a weekly CSV file inside the Input folder.

The expected columns are:

Week, Date, Type, Category, Region, Amount, Description

4. Run the automation

python financial_automation.py

The program will monitor the Input folder and automatically process newly created CSV files.

5. Refresh the Power BI report

Open the Power BI Desktop report and select Refresh to load the latest processed data.

Note: Python file processing is automated, while Power BI Desktop refresh is performed manually.

PROJECT OUTCOMES 

-Successfully developed and tested a weekly financial reporting pipeline that:

-Automates CSV file detection and processing.

-Performs data validation and cleaning.

-Prevents duplicate file processing.

-Handles invalid files without replacing valid reporting outputs.

-Maintains processing logs and file history.

-Generates consistent weekly output files.

-Integrates Python-based processing with Power BI reporting.

FUTURE ENHANCEMENTS

-Automated Power BI dataset refresh.

-Email notifications for processing failures.

-Additional reporting and monitoring capabilities.

Project Domain: Data Analytics | Business Intelligence | Process Automation

Tools: Python | Pandas | Power BI | Watchdog
Maintain historical weekly outputs and a consistent reporting file.

Integrate Python automation with Power BI.
