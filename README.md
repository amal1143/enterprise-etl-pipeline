# Enterprise ETL Pipeline

A production-style ETL (Extract, Transform, Load) pipeline built with Python.

## Features

- Extract data from REST APIs
- Clean and transform data using Pandas
- Save processed data to CSV
- Load data into PostgreSQL
- UPSERT support
- Logging
- Retry mechanism
- Email notifications
- Slack notifications
- Docker support
- GitHub Actions CI

## Tech Stack

- Python 3
- Pandas
- SQLAlchemy
- PostgreSQL
- Requests
- Pytest
- Docker
- GitHub Actions

## Project Structure

```
enterprise-etl-pipeline/
│
├── app/
├── tests/
├── data/
├── logs/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Installation

```bash
git clone <repository-url>
cd enterprise-etl-pipeline

python -m venv venv

# Windows
venv\Scripts\activate

pip install -r requirements.txt
```

## Run

```bash
python -m app.main
```

## Run Tests

```bash
pytest
```

## Author

Amal C