from flask import Flask, render_template, request, redirect, url_for
from flask_sqlalchemy import SQLAlchemy

app = Flask(__name__)

# SQLite Database
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///complaints.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Complaint Model
class Complaint(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100))
    description = db.Column(db.String(500))
    location = db.Column(db.String(100))
    status = db.Column(db.String(50), default="Pending")  # Pending by default

with app.app_context():
    db.create_all()

# ----- User Side -----
@app.route('/')
def home():
    complaints = Complaint.query.all()
    return render_template('index.html', complaints=complaints)

@app.route('/submit', methods=['POST'])
def submit():
    title = request.form['title']
    description = request.form['description']
    location = request.form['location']

    new_complaint = Complaint(title=title, description=description, location=location)
    db.session.add(new_complaint)
    db.session.commit()

    return redirect(url_for('home'))

# Optional: quick mark resolved button
@app.route('/update/<int:id>')
def update(id):
    complaint = Complaint.query.get(id)
    if complaint:
        complaint.status = "Resolved"
        db.session.commit()
    return redirect(url_for('home'))

# ----- Admin Side -----
@app.route('/admin')
def admin():
    complaints = Complaint.query.all()
    return render_template('admin.html', complaints=complaints)

@app.route('/update_status/<int:id>', methods=['POST'])
def update_status(id):
    complaint = Complaint.query.get(id)
    if complaint:
        new_status = request.form['status']  # Pending, In Progress, Resolved
        complaint.status = new_status
        db.session.commit()
    return redirect(url_for('admin'))

if __name__ == '__main__':
    app.run(debug=True)
