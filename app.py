"""
UNIPD PhD Supervisor Form - Flask Application
Corso di Python - Progetto Finale
"""

from flask import Flask, render_template, request, jsonify, send_from_directory
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime
import os
import json

# ── App setup ──────────────────────────────────────────────────────────────────
app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['UPLOAD_FOLDER'] = 'uploads'
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024 * 1024  # 16MB max upload

db = SQLAlchemy(app)

# ── Database Models ────────────────────────────────────────────────────────────
class Submission(db.Model):
    """Main form submission model"""
    id                  = db.Column(db.Integer, primary_key=True)
    timestamp           = db.Column(db.DateTime, default=datetime.utcnow)

    # Supervisor
    supervisor_name     = db.Column(db.String(200))
    supervisor_email    = db.Column(db.String(200))
    co_supervisor       = db.Column(db.String(200))
    academic_year       = db.Column(db.String(20))
    submission_date     = db.Column(db.String(20))

    # Candidate
    candidate_name      = db.Column(db.String(200))
    student_id          = db.Column(db.String(50))
    phd_course          = db.Column(db.String(200))
    cycle               = db.Column(db.String(20))
    curriculum          = db.Column(db.String(200))
    study_year          = db.Column(db.String(10))
    thesis_title        = db.Column(db.Text)

    # Evaluation
    annual_opinion      = db.Column(db.String(50))
    year3_proc          = db.Column(db.String(50))
    final_admission     = db.Column(db.String(50))

    # Written judgment (year 3)
    j_progress          = db.Column(db.Text)
    j_topic             = db.Column(db.Text)
    j_research_q        = db.Column(db.Text)
    j_debate            = db.Column(db.Text)
    j_literature        = db.Column(db.Text)
    j_method_overview   = db.Column(db.Text)
    j_methodology       = db.Column(db.Text)
    j_contribution      = db.Column(db.Text)
    j_overall           = db.Column(db.Text)

    # Referees (stored as JSON)
    referees_json       = db.Column(db.Text)

    # Commission (stored as JSON)
    commission_json     = db.Column(db.Text)

    # Signed PDF
    pdf_filename        = db.Column(db.String(300))

    def to_dict(self):
        return {
            'id':               self.id,
            'timestamp':        self.timestamp.isoformat(),
            'supervisor_name':  self.supervisor_name,
            'supervisor_email': self.supervisor_email,
            'candidate_name':   self.candidate_name,
            'student_id':       self.student_id,
            'phd_course':       self.phd_course,
            'cycle':            self.cycle,
            'curriculum':       self.curriculum,
            'study_year':       self.study_year,
            'thesis_title':     self.thesis_title,
            'annual_opinion':   self.annual_opinion,
            'year3_proc':       self.year3_proc,
            'final_admission':  self.final_admission,
            'pdf_filename':     self.pdf_filename,
        }


# ── Routes ─────────────────────────────────────────────────────────────────────

@app.route('/')
def index():
    """Serve the main form"""
    return render_template('index.html')


@app.route('/api/submit', methods=['POST'])
def submit_form():
    """Save form submission to SQLite database"""
    try:
        data = request.get_json()
        if not data:
            return jsonify({'result': 'error', 'message': 'No data received'}), 400

        # Build referees list
        referees = []
        for i in range(1, 5):
            name = data.get(f'ref{i}Name', '').strip()
            if name:
                referees.append({
                    'name':        name,
                    'institution': data.get(f'ref{i}Inst', ''),
                    'email':       data.get(f'ref{i}Email', ''),
                    'type':        'Titolare' if i <= 2 else 'Supplente'
                })

        # Build commission list
        commission = []
        for i in range(1, 7):
            name = data.get(f'comm{i}Name', '').strip()
            if name:
                commission.append({
                    'name':        name,
                    'institution': data.get(f'comm{i}Inst', ''),
                    'ssd':         data.get(f'comm{i}SSD', ''),
                    'email':       data.get(f'comm{i}Email', ''),
                    'type':        'Titolare' if i <= 3 else 'Supplente'
                })

        submission = Submission(
            supervisor_name   = data.get('supervisorName', ''),
            supervisor_email  = data.get('supervisorEmail', ''),
            co_supervisor     = data.get('coSupervisor', ''),
            academic_year     = data.get('academicYear', ''),
            submission_date   = data.get('submissionDate', ''),
            candidate_name    = data.get('candidateName', ''),
            student_id        = data.get('studentId', ''),
            phd_course        = data.get('phdCourse', ''),
            cycle             = data.get('cycle', ''),
            curriculum        = data.get('curriculum', ''),
            study_year        = data.get('studyYear', ''),
            thesis_title      = data.get('thesisTitle', ''),
            annual_opinion    = data.get('annualOpinion', ''),
            year3_proc        = data.get('year3Proc', ''),
            final_admission   = data.get('finalAdmission', ''),
            j_progress        = data.get('j_progress', ''),
            j_topic           = data.get('j_topic', ''),
            j_research_q      = data.get('j_researchQ', ''),
            j_debate          = data.get('j_debate', ''),
            j_literature      = data.get('j_literature', ''),
            j_method_overview = data.get('j_method_overview', ''),
            j_methodology     = data.get('j_methodology', ''),
            j_contribution    = data.get('j_contribution', ''),
            j_overall         = data.get('j_overall', ''),
            referees_json     = json.dumps(referees),
            commission_json   = json.dumps(commission),
        )

        db.session.add(submission)
        db.session.commit()

        return jsonify({'result': 'success', 'id': submission.id})

    except Exception as e:
        db.session.rollback()
        return jsonify({'result': 'error', 'message': str(e)}), 500


@app.route('/api/upload-pdf/<int:submission_id>', methods=['POST'])
def upload_pdf(submission_id):
    """Upload signed PDF and link it to a submission"""
    try:
        submission = Submission.query.get_or_404(submission_id)

        if 'pdf' not in request.files:
            return jsonify({'result': 'error', 'message': 'No file provided'}), 400

        file = request.files['pdf']
        if file.filename == '':
            return jsonify({'result': 'error', 'message': 'No file selected'}), 400

        if not file.filename.lower().endswith('.pdf'):
            return jsonify({'result': 'error', 'message': 'Only PDF files allowed'}), 400

        # Save with unique name
        filename = f"giudizio_{submission_id}_{submission.candidate_name.replace(' ', '_')}_{datetime.utcnow().strftime('%Y%m%d%H%M%S')}.pdf"
        filepath = os.path.join(app.config['UPLOAD_FOLDER'], filename)
        file.save(filepath)

        # Update submission record
        submission.pdf_filename = filename
        db.session.commit()

        return jsonify({'result': 'success', 'filename': filename})

    except Exception as e:
        return jsonify({'result': 'error', 'message': str(e)}), 500


@app.route('/api/submissions', methods=['GET'])
def get_submissions():
    """Get all submissions (coordinator dashboard)"""
    submissions = Submission.query.order_by(Submission.timestamp.desc()).all()
    return jsonify([s.to_dict() for s in submissions])


@app.route('/api/submissions/<int:submission_id>', methods=['GET'])
def get_submission(submission_id):
    """Get a single submission by ID"""
    submission = Submission.query.get_or_404(submission_id)
    data = submission.to_dict()
    data['referees']   = json.loads(submission.referees_json or '[]')
    data['commission'] = json.loads(submission.commission_json or '[]')
    data['j_progress'] = submission.j_progress
    data['j_topic']    = submission.j_topic
    data['j_overall']  = submission.j_overall
    return jsonify(data)


@app.route('/uploads/<filename>')
def download_pdf(filename):
    """Serve uploaded PDF files"""
    return send_from_directory(app.config['UPLOAD_FOLDER'], filename)


@app.route('/dashboard')
def dashboard():
    """Coordinator dashboard - view all submissions"""
    submissions = Submission.query.order_by(Submission.timestamp.desc()).all()
    return render_template('dashboard.html', submissions=submissions)


# ── Init DB and run ────────────────────────────────────────────────────────────
if __name__ == '__main__':
    with app.app_context():
        db.create_all()
        print("Database initialized!")
        print("Open http://localhost:5000 in your browser")
    app.run(debug=True, port=5000)
