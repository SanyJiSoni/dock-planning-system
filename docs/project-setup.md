# Project Setup

## Project Name
Dock Planning Automation System

## Objective
To automate dock allocation and dock plan generation for logistics distribution centers.

## Initial Technology Stack

| Layer | Technology |
|---|---|
| Frontend | React |
| Backend | FastAPI |
| Database | PostgreSQL |
| Scheduling | OR-Tools |
| PDF | ReportLab |

## Initial Folder Structure

/backend
/frontend
/docs
/sample-data

## Issue Faced

Virtual environment activation failed because venv folder was not created successfully.

## Solution

### Verify current location
Get-Location

### Create virtual environment
python -m venv venv

### Activate environment
.\venv\Scripts\Activate

### Install packages
pip install fastapi uvicorn

### Run backend
python -m uvicorn app.main:app --reload