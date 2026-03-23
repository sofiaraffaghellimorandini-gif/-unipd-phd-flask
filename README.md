# UNIPD PhD Supervisor Form — Flask Application
**Final Project — Python Course**

## Project Description
A full-stack web application built with Flask for managing PhD supervisor activities at the University of Padova (FISPPA Department).

The system guides supervisors through a bilingual (Italian/English) multi-step form to:
- Submit the annual evaluation for 1st and 2nd year PhD candidates
- Write the final admission judgment for thesis discussion (3rd year)
- Select external referees for thesis evaluation
- Appoint the thesis examination board
- Upload the signed PDF judgment document

All submissions are stored in a local SQLite database and accessible via a coordinator dashboard.

## Architecture

```
unipd-phd-flask/
├── app.py                  ← Flask app + REST API routes + SQLAlchemy models
├── templates/
│   ├── index.html          ← Bilingual form (IT/EN) with multi-step navigation
│   └── dashboard.html      ← Coordinator dashboard (view all submissions)
├── static/                 ← Static assets
├── uploads/                ← Uploaded signed PDFs
├── database.db             ← SQLite database (auto-created on first run)
└── requirements.txt        ← Python dependencies
```

## Technologies
- **Flask** — Python web framework
- **Flask-SQLAlchemy** — ORM for SQLite database
- **SQLite** — lightweight local database (no configuration required)
- **HTML/CSS/JavaScript** — bilingual frontend (IT/EN) with dynamic branching logic

## API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Serve the main form |
| `POST` | `/api/submit` | Save form submission to database |
| `POST` | `/api/upload-pdf/<id>` | Upload signed PDF linked to a submission |
| `GET` | `/api/submissions` | Get all submissions as JSON |
| `GET` | `/api/submissions/<id>` | Get a single submission as JSON |
| `GET` | `/dashboard` | Coordinator dashboard (HTML) |
| `GET` | `/uploads/<filename>` | Download a signed PDF |

## Installation & Setup

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run the application
python app.py

# 3. Open in browser
# http://localhost:5000          ← Supervisor form
# http://localhost:5000/dashboard  ← Coordinator dashboard
```

## Production Version
This project also has a production version deployed on GitHub Pages:
- **Live form:** https://sofiaraffaghellimorandini-gif.github.io/unipd-phd-form
- **Database:** Google Sheets (via Google Apps Script)
- **PDF storage:** Google Drive

The Flask version demonstrates how the same project can be implemented with a proper Python backend, REST API, and relational database.

## Author
Sofia Raffaghelli Morandini — Università degli Studi di Padova
