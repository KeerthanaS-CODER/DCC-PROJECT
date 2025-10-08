from flask import Flask, render_template, request, redirect
from pymongo import MongoClient
from bson import ObjectId
import os

app = Flask(__name__)

# MongoDB Atlas connection (use environment variable on Render)
client = MongoClient(os.environ.get("mongodb+srv://keerthikms1047:r.8y9ZAAG2ts%40hx@cluster0.3xiqy.mongodb.net/"))
db = client['complaint_db']
complaints = db['complaints']

@app.route('/')
def home():
    all_complaints = list(complaints.find())
    return render_template('index.html', complaints=all_complaints)

@app.route('/submit', methods=['POST'])
def submit():
    description = request.form['description']
    location = request.form['location']
    complaints.insert_one({
        'description': description,
        'location': location,
        'status': "Pending"
    })
    return redirect('/')

@app.route('/admin')
def admin():
    all_complaints = list(complaints.find())
    return render_template('admin.html', complaints=all_complaints)

@app.route('/update_status/<id>', methods=['POST'])
def update_status(id):
    new_status = request.form['status']
    complaints.update_one({'_id': ObjectId(id)}, {'$set': {'status': new_status}})
    return redirect('/admin')

if __name__ == '__main__':
    app.run(debug=True)
