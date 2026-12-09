# National Measles Information Dashboard

This project implements a Python-based REST API using FastAPI and SQLite for backend development, Streamlit to deploy a user interface, and Amazon (AWS) S3 for data management. 

## Team Roles
Brianna Willis: Backend development, data management, and testing.
Xa'Nah Greene: Frontend development, data visualization, and (Continuous Integration and Continuous Delivery) CI/CD setup.

## Planned Milestones
Capstone Project Planning Phase 1: Dec 2 at 11:30pm
- Team Formation and Role Assignment
- GitHub Project Setup
- Define Project Requirements
- Select Dataset(s)
- Specify Technical Features
- Develop Architecture Diagrams
- Produce a 500 Word Project Proposal
- Conduct Peer Reviews

Capstone Project Phase 2: Dec 10 at 5pm
- Backend Development
  - FastAPI Implementation
  - SQLite Database
  - Google Cloud Storage Integration
 - Frontend Development
  - Streamlit Dashboard
- Testing
- CI/CD Setup
  - Configure a GitHub Actions pipeline to:
    - Run Pytest and flake8 on every push to the main branch.
    - Deploy the FastAPI backend to a cloud environment (e.g., Google Cloud Run, if feasible).
  - Document the CI/CD setup in the GitHub README.
- API Performance Analysis
- Documentation

Capstone Presentation: Dec 9 at 11:30pm
- Application Completion
  - Backend Finalization
  - Frontend Finalization
- Bias Mitigation and Privacy
- CI/CD Finalization
- Documentation
- Presentation
  - Prepare a 5-7 minute live demo
  - Prepare a 5-7 slide presentation
 
## Project Structure

```text
Capstone-Project/
├── .github/
│   └── workflows/
│   └──── CI_CD.yml
├── docs/
│   └── APCapstonePresentation.pptx
│   └── measles_dashboard.docx
├── data/
├─── diagrams/
│   └──── dashboard_architecture.png
├─── raw_data/
│   └──── MeaslesCasesMap.csv
│   └──── MeaslesCasesYear.csv
│   └──── MeaslesKindergartenVaccinations.csv
├─── processed_data/
│   └──── measles.db
├── src/
│   └── client.py
│   └── server.py
│   └── main.py
│   └── backup_s3.py
├── tests/
│   └── performance.py
│   └── test_server.py
│   └── test_frontend.py
├── .gitignore
├── requirements.txt
└── README.md
```

## 1. Environment Setup

Clone the GitHub repository and navigate to the project root.

Initialize and activate a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
```

Install project dependencies:

```bash
pip install -r requirements.txt
```

All commands listed below should be executed from the
project root directory.

## 2. Data Processing & Storage Layer

### Source File: src/main.py

The data processing layer retrieves the raw CSV datasets,
standardizes column names, removes duplicate records,
and stores the processed data in a SQLite database.

Raw datasets are stored in:

- data/raw_data/

Processed data is stored in:

- data/processed_data/measles.db

Initialize the database:

```bash
python src/main.py
```

Access the SQLite database:

```bash
sqlite3 data/processed_data/measles.db
```

Verify database tables:

```sql
.tables

SELECT * FROM map_cases LIMIT 5;
SELECT * FROM national_cases LIMIT 5;
SELECT * FROM vaccination LIMIT 5;
```

Exit the SQLite interface:

```sql
.quit
```

Note: Executing main.py again replaces the existing database
tables with data from the original CSV files.

## 3. Backend Development Layer

### Source File: src/server.py

The backend application uses FastAPI to facilitate
communication between the SQLite database and the
Streamlit frontend application through REST API endpoints.

Initialize the database if it does not already exist:

```bash
python src/main.py
```

Start the FastAPI backend:

```bash
uvicorn server:app --app-dir src --reload
```

Backend URL:

http://127.0.0.1:8000

Interactive API documentation (Swagger UI):

http://127.0.0.1:8000/docs

### API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | /data/map | Retrieve geographical case data |
| GET | /data/map/{location}/{year} | Retrieve cases by location and year |
| DELETE | /data/map/{location}/{year} | Delete location and year records |
| DELETE | /data/map/{location} | Delete location records |
| PATCH | /data/map/{location} | Update geographical case data |
| GET | /data/national | Retrieve national case data |
| PUT | /data/national/{year} | Update national case records |
| POST | /data/national/{year} | Insert national case records |
| PATCH | /data/national | Modify national case records |
| DELETE | /data/national/{year} | Delete national case records |
| GET | /data/vaccination | Retrieve vaccination data |

### Authentication

GET requests are publicly accessible.

Data modification and deletion operations require an API key.

Configure the API key before starting the backend:

```bash
export MEASLES_API_KEY="your-api-key"
```

Include the API key in the X-API-Key request header when
performing POST, PUT, PATCH, or DELETE operations.

API keys should not be committed to the GitHub repository.

## 4. Frontend Development Layer

### Source File: src/client.py

The frontend application uses Streamlit to provide an
interactive interface for data analysis and visualization.

Data is retrieved from the FastAPI backend using HTTP
requests and converted into Pandas DataFrames.

### Terminal 1: Backend

Activate the virtual environment and initialize the
database if it does not already exist.

```bash
source .venv/bin/activate
python src/main.py
uvicorn server:app --app-dir src --reload
```

### Terminal 2: Frontend

Open a separate terminal from the project root.

```bash
source .venv/bin/activate
streamlit run src/client.py
```

Frontend URL:

http://localhost:8501

The FastAPI backend must remain active while the
Streamlit application is running.

### Frontend Data Retrieval

The following endpoints provide the primary datasets
used for dashboard development:

- /data/map
- /data/national
- /data/vaccination

The frontend does not require direct access to the
SQLite database or AWS credentials.

## 5. Cloud Storage & Data Management Layer

### Source File: src/backup_s3.py

Amazon Web Services (AWS S3) is used to provide
persistent cloud storage for SQLite database backups.

Configure AWS credentials using the AWS CLI:

```bash
aws configure
```

Specify the designated S3 bucket:

```bash
export MEASLES_S3_BUCKET="your-bucket-name"
```

Execute the database backup:

```bash
python src/backup_s3.py
```

The backup process creates a timestamped snapshot
of the SQLite database and uploads it to the
designated S3 bucket.

SQLite serves as the application's active database,
while AWS S3 provides persistent backup storage.

AWS credentials must not be stored in the GitHub
repository.

## 6. Testing Layer

### Source File: tests/test_server.py

Pytest is used to evaluate backend functionality,
API responses, authentication, and CRUD operations.

Execute the testing suite:

```bash
python -m pytest tests/ -v
```

Testing includes:

- API endpoint availability
- Data retrieval
- Record insertion
- Record modification
- Record deletion
- Authentication and authorization
- HTTP status codes
- Error handling

The testing suite uses a temporary SQLite database
to prevent modifications to the application's
production dataset.

## 7. CI/CD Layer
Automatic pipeline that validates code quality and functionality of every push and pull request.

- Environmeny Setup: Ubuntu-latest (Python 3.12) and installs depndencies from requirements.txt
- Code Quality (flake8): Syntax errors, undefined variables, and functionality
- Automated Testing (pytest)
- Deployment

## 8. Documentation

Additional project documentation is stored in docs/.

- Project Proposal
- Architecture Diagrams
- Peer Reviews
- Backend Documentation (measles_dashboard.docx)