# Project Comment

## UNIPD PhD Supervisor Form — Flask Web Application

This project was developed as part of a Python course final project, building on a real-world administrative tool used at the University of Padova (FISPPA Department).

### Background & Motivation

The University of Padova requires PhD supervisors to formally evaluate their doctoral candidates each year and, in the third year, to submit more complex documentation for external evaluation and final thesis examination. This process was previously managed through a basic Google Form, which lacked structure, branding, and a proper data management system.

This project replaces that workflow with a full-stack web application built entirely in Python using Flask.

### What the Application Does

The application guides PhD supervisors through a structured, bilingual (Italian/English) multi-step form that adapts dynamically based on the candidate's year of study:

- **1st and 2nd year:** Collects the supervisor's annual evaluation (favourable or critical)
- **3rd year:** Branches into three distinct procedures:
  1. **Final Judgment** — a detailed written evaluation of the thesis
  2. **Referee Selection** — nomination of external evaluators (2 primary + 2 substitutes)
  3. **Examination Board** — appointment of the thesis defence committee (up to 6 members)

At the end of each submission, the supervisor can generate a PDF of the completed form, print and sign it, and upload the signed version back to the system.

### Technical Implementation

The application demonstrates several core Python and web development concepts:

- **Flask** for routing and serving the web application
- **Flask-SQLAlchemy** with **SQLite** for data persistence
- **REST API design** with JSON endpoints for form submission and file upload
- **File handling** for PDF upload and storage
- **Jinja2 templating** for the coordinator dashboard
- **Frontend logic** in JavaScript for dynamic form branching and bilingual support

### Real-World Context

This Flask version is a course implementation of a production system. The production version is deployed on GitHub Pages with Google Sheets as the database and Google Drive for PDF storage. The Flask version demonstrates how the same system can be rebuilt with a proper Python backend, making it suitable for deployment on a university server with authentication and a more robust data pipeline.
