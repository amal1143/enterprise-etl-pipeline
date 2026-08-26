# Enterprise ETL Pipeline — Data Extraction, Transformation & PostgreSQL Dashboard

A production-oriented ETL pipeline designed to extract data, transform and validate it, load the processed data into a PostgreSQL warehouse, and monitor ETL execution through an interactive Django web dashboard.

**Team:** Enterprise ETL Pipeline Team  
**Team Leader:** Keerthanapriya S.  
**Team Member:** Amal C.  
**Team Member:** GuthikondaSriPriya  
**Team Member:** Shrinithi.N
**Repository:** enterprise-etl-pipeline  
**Branch:** `main`  
**Status:** Completed and Review-Ready

---

# 🔍 Project Overview

The Enterprise ETL Pipeline is an end-to-end data engineering project that demonstrates the complete ETL workflow:

```text
Source Data
    ↓
Extraction
    ↓
Transformation
    ↓
Validation
    ↓
PostgreSQL Warehouse
    ↓
ETL Logging
    ↓
Django Dashboard

The system provides a centralized dashboard to monitor ETL jobs, their execution status, records loaded, and processing logs.

The project combines:

Python-based ETL processing
Django web application
PostgreSQL database
ETL job tracking
ETL execution logging
Data transformation and validation
SQL database scripts
Management commands
Dashboard monitoring
Git-based version control

🎯 Project Objectives

The main objectives of the project are:

Extract data from source files or external sources
Clean and transform raw data
Validate processed records
Load transformed data into PostgreSQL
Track ETL job execution
Maintain execution logs
Display ETL statistics through a web dashboard
Monitor successful and failed jobs
Provide a simple interface for reviewing ETL activity

                Source Data
                    │
                    ▼
             ┌──────────────┐
             │   Extract    │
             └──────────────┘
                    │
                    ▼
             ┌──────────────┐
             │  Transform   │
             └──────────────┘
                    │
                    ▼
             ┌──────────────┐
             │  Validate    │
             └──────────────┘
                    │
                    ▼
             ┌──────────────┐
             │    Load      │
             └──────────────┘
                    │
                    ▼
          ┌────────────────────┐
          │    PostgreSQL      │
          │     Warehouse      │
          └────────────────────┘
                    │
                    ▼
          ┌────────────────────┐
          │    Django ETL      │
          │     Dashboard      │
          └────────────────────┘
                    │
          ┌─────────┴─────────┐
          ▼                   ▼
      ETL Jobs             ETL Logs

| Technology | Purpose                            |
| ---------- | ---------------------------------- |
| Python     | ETL processing                     |
| Django     | Web dashboard and backend          |
| PostgreSQL | Data warehouse                     |
| SQL        | Database schema and queries        |
| Pandas     | Data processing and transformation |
| Git        | Version control                    |
| GitHub     | Source code collaboration          |

📊 ETL Dashboard

The Django dashboard provides an overview of ETL pipeline execution.

The dashboard displays:

Total Jobs
Successful Jobs
Failed Jobs
Records Loaded
Recent ETL Jobs
Source information
Job status
ETL execution information
Logs

The dashboard provides a centralized view of the ETL pipeline.

📋 Dashboard Statistics

The dashboard tracks the following metrics:

Total Jobs

Displays the total number of ETL jobs executed.

Successful Jobs

Displays the number of ETL jobs completed successfully.

Failed Jobs

Displays the number of ETL jobs that encountered an error.

Records Loaded

Displays the total number of records loaded by the ETL pipeline.

📝 ETL Job Monitoring

Each ETL execution is tracked as an ETLJob.

The job model maintains:

Job name
Source
Status
Records loaded
Start time
Completion time
Error message

Supported job statuses:

RUNNING
SUCCESS
FAILED
📜 ETL Logging

The system maintains execution logs using the ETLLog model.

Supported log levels:

INFO
WARNING
ERROR
SUCCESS

Each log contains:

Related ETL job
Log level
Message
Created timestamp

The logs can be viewed through the dedicated Logs page in the Django dashboard.

📅 Week-by-Week Progress
Week 1 — Project Setup & ETL Foundation

During Week 1, the project foundation and ETL structure were established.

Completed activities included:

Created the Django project structure
Created the ETL application
Configured the initial database integration
Designed the ETL job tracking model
Designed the ETL logging model
Created PostgreSQL-related SQL scripts
Organized project folders for ETL processing
Established the initial data pipeline structure
Week 1 Outcome

The basic foundation required for executing and monitoring ETL jobs was established.

📅 Week 2 — ETL Processing & Data Pipeline

During Week 2, the ETL processing workflow was developed and integrated with the project.

Completed activities included:

Implemented ETL processing components
Added extraction and transformation workflow
Added data processing logic
Added database loading support
Added ETL management command
Added job execution tracking
Added record loading tracking
Added error handling and logging support
Prepared the pipeline for PostgreSQL warehouse synchronization
Week 2 Outcome

The core ETL workflow was integrated with the Django application and PostgreSQL-based warehouse layer.

📅 Week 3 — Django Dashboard & Monitoring

The Django monitoring dashboard was implemented.

Completed features:

Enterprise ETL dashboard homepage
ETL statistics cards
Total jobs counter
Successful jobs counter
Failed jobs counter
Records loaded counter
Recent ETL jobs table
Job status display
Source display
Logs page
ETL log monitoring

The dashboard provides a simple interface for monitoring the pipeline without directly querying the database.

📅 Week 4 — Integration, Testing & Git Collaboration

Final integration and repository management activities were completed.

Activities included:

Integrated ETL components
Connected Django dashboard with ETL models
Verified PostgreSQL configuration
Tested dashboard output
Verified ETL job statistics
Verified logs page
Organized project files
Added Git version control
Created structured commits
Pushed the project to the GitHub repository
Verified the main branch
Completed repository synchronization
🗂️ Project Structure
enterprise-etl-pipeline/
│
├── ETlapp/
│   ├── management/
│   │   └── commands/
│   │       └── run_etl.py
│   │
│   ├── migrations/
│   │
│   ├── templates/
│   │   ├── homepage.html
│   │   ├── logs.html
│   │   └── base.html
│   │
│   ├── admin.py
│   ├── apps.py
│   ├── models.py
│   ├── urls.py
│   ├── views.py
│   └── tests.py
│
├── ETlproject/
│   ├── settings.py
│   ├── urls.py
│   ├── wsgi.py
│   └── asgi.py
│
├── data/
│   └── source data files
│
├── etl/
│   └── ETL processing modules
│
├── sql/
│   └── create_customers_table.sql
│
├── manage.py
├── .gitignore
└── README.md
🗄️ Database

The project uses PostgreSQL as the warehouse database.

The Django database configuration connects to PostgreSQL using:

ENGINE: django.db.backends.postgresql
HOST: localhost
PORT: 5432

The ETL system stores job execution information and log information in the database.

🚀 Quick Start
1. Clone the Repository
git clone https://github.com/amal1143/enterprise-etl-pipeline.git
cd enterprise-etl-pipeline
2. Create Virtual Environment
Windows
python -m venv .venv
.venv\Scripts\activate
3. Install Dependencies
pip install -r requirements.txt
🐘 PostgreSQL Configuration

Make sure PostgreSQL is installed and running.

Create the required database and configure the database credentials in Django settings or environment variables.

Example:

Database: enter
User: postgres
Host: localhost
Port: 5432
▶️ Run Django Application

Apply migrations:

python manage.py makemigrations
python manage.py migrate

Start the development server:

python manage.py runserver

Open the dashboard:

http://127.0.0.1:8000/

Open the logs page:

http://127.0.0.1:8000/logs/
⚙️ Run ETL Pipeline

The ETL pipeline can be executed using the Django management command:

python manage.py run_etl

The ETL execution creates and updates job information that can be monitored from the dashboard.

📈 Dashboard Output

A successful dashboard execution displays:

Enterprise ETL Pipeline Dashboard

Total Jobs
Successful
Failed
Records Loaded

Recent ETL Jobs

Job | Source | Status | Extracted | Transformed | Loaded

Example:

Total Jobs       : 3
Successful       : 2
Failed           : 1
Records Loaded   : 2230
🧪 Testing

Django tests can be executed using:

python manage.py test

The dashboard and ETL workflow should also be verified manually after running the ETL command.

🔄 ETL Workflow

The complete workflow is:

1. Read Source Data
        ↓
2. Extract Records
        ↓
3. Clean Data
        ↓
4. Transform Data
        ↓
5. Validate Records
        ↓
6. Load Into PostgreSQL
        ↓
7. Update ETL Job Status
        ↓
8. Store ETL Logs
        ↓
9. Display Results In Dashboard
📌 Error Handling

The pipeline tracks failed ETL executions using the job status:

FAILED

Error information can be stored in the ETL job record through the error_message field.

ETL logs can additionally record:

INFO
WARNING
ERROR
SUCCESS

This makes it easier to identify and troubleshoot pipeline failures.

👥 Team Contributions
Member	Role / Contribution	Status
Keerthanapriya S.	Team Leader — ETL Pipeline Coordination, Django Dashboard, Integration & Repository Management	✅ Done
Amal C.	ETL Pipeline Development, Data Processing & PostgreSQL Integration	✅ Done
📌 Git & Collaboration

The project was maintained using Git and GitHub.

The repository uses:

main

as the primary branch.

Development work was committed in logical stages covering:

ETL models
Django views
Dashboard homepage
ETL logs page
ETL management command
Django configuration
Database and SQL components
Project integration

🗃️ Commit History Note

During the development and repository synchronization process, some earlier Week 1 and Week 2 commits were no longer visible in the final branch history because of repository history changes and synchronization.

The corresponding project work was retained and integrated into the final project structure.

Therefore, the current Git history may not show every original development commit separately, even though the implemented functionality is present in the final repository.

The final repository was synchronized with the collaboration repository and verified using:

git status

with the working tree clean.

🎯 Key Achievements
Complete ETL Workflow
Implemented extraction, transformation, validation and loading workflow.
PostgreSQL Warehouse Integration
Integrated the ETL pipeline with PostgreSQL.
Django Monitoring Dashboard
Created a web dashboard for monitoring ETL execution.
Job Tracking
Added tracking for running, successful and failed jobs.
ETL Logging
Implemented structured ETL execution logs.
Records Monitoring
Added total records loaded statistics.
Management Command
Added a Django management command for ETL execution.
GitHub Collaboration
Maintained the project using Git and GitHub with structured commits.
🔮 Future Improvements

Possible future enhancements include:

Automated scheduled ETL execution
Celery-based background processing
Real-time dashboard updates
Advanced ETL performance metrics
Data quality reports
Authentication and role-based dashboard access
Email notifications for failed ETL jobs
Docker deployment
CI/CD automation
Cloud PostgreSQL deployment
Interactive ETL performance charts
🏁 Final Project Status

Status: Completed and Review-Ready ✅

The Enterprise ETL Pipeline successfully demonstrates an end-to-end data engineering workflow integrating:

Source Data
     ↓
Extraction
     ↓
Transformation
     ↓
Validation
     ↓
PostgreSQL
     ↓
ETL Job Tracking
     ↓
ETL Logging
     ↓
Django Dashboard
     ↓
GitHub Collaboration


