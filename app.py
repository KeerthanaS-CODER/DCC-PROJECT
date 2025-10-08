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
    status = db.Column(db.String(50), default="Pending")

# Create tables
with app.app_context():
    db.create_all()

# Home page - list complaints and submission form
@app.route('/')
def home():
    complaints = Complaint.query.all()
    return render_template('index.html', complaints=complaints)

# Submit a new complaint
@app.route('/submit', methods=['POST'])
def submit():
    title = request.form['title']
    description = request.form['description']
    location = request.form['location']

    new_complaint = Complaint(title=title, description=description, location=location)
    db.session.add(new_complaint)
    db.session.commit()

    return redirect(url_for('home'))

# Admin panel - view all complaints
@app.route('/admin')
def admin():
    complaints = Complaint.query.all()
    return render_template('admin.html', complaints=complaints)

# Update complaint status
@app.route('/update_status/<int:id>', methods=['POST'])
def update_status(id):
    complaint = Complaint.query.get(id)
    if complaint:
        new_status = request.form['status']
        complaint.status = new_status
        db.session.commit()
    return redirect(url_for('admin'))

# Optional: mark as resolved directly (used in index.html table button)
@app.route('/update/<int:id>')
def update(id):
    complaint = Complaint.query.get(id)
    if complaint:
        complaint.status = "Resolved"
        db.session.commit()
    return redirect(url_for('home'))

if __name__ == '__main__':
    app.run(debug=True)
