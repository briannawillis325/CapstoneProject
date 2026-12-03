# National Measles Information Dashboard

This project implements a Python-based REST API using FastAPI and SQLite for backend development, Streamlit to deploy a user interface, and Amazon (AWS) S3 for data management. 

## Team Roles
Brianna Willis: Backend development, data management, and testing.
Xa'nah Greene: Frontend development, data visualization, and (Continuous Integration and Continuous Delivery) CI/CD setup.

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
├── docs/
│   └── measles_dashboard.docx
├── data/
├─── diagrams/
│   └──── dashboard_architecture.png
├─── raw_data/
│   └──── MeaslesCasesMap.csv
│   └──── MeaslesCasesYear.csv
│   └──── MeaslesKindergartenVaccinations.csv
├─── CI/CD Setup/
│   └── CI_CD.yml
├─── processed_data/

├── src/
│   └── client.py
│   └── server.py
│   └── main.py
│   └── backup_s3.py
├── .gitignore
├── requirements.txt
└── README.md
```
