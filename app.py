
from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv
import json
import os

load_dotenv()

app = Flask(
    __name__,
    template_folder='templates'
)

# MongoDB Connection
client = MongoClient(
    os.getenv("MONGO_URI"),
    serverSelectionTimeoutMS=5000
)

db = client["student_db"]
collection = db["students"]


# TASK 1: JSON API
@app.route('/api')
def get_data():
    with open('data.json', 'r') as file:
        data = json.load(file)

    return jsonify(data)


# TASK 2: Display Form
@app.route('/')
def home():
    return render_template('form.html')


# Submit Form
@app.route('/submit', methods=['POST'])
def submit():

    name = request.form.get('name', '').strip()
    email = request.form.get('email', '').strip()
    course = request.form.get('course', '').strip()

    if not name or not email or not course:
        return render_template(
            'form.html',
            error="All fields are required!"
        )

    try:
        # Check MongoDB connection
        client.admin.command('ping')

        student = {
            "name": name,
            "email": email,
            "course": course
        }

        collection.insert_one(student)

        return redirect(url_for('success'))

    except Exception as e:
        return render_template(
            'form.html',
            error=f"Something went wrong: {e}"
        )


# Success Page
@app.route('/success')
def success():
    return render_template('success.html')


if __name__ == '__main__':
    app.run(debug=True)
