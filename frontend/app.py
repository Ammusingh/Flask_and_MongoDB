
from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv
import json
import os
import requests

load_dotenv()

app = Flask(__name__)

# TASK 2: Display Form
@app.route('/')
def home():
    return render_template('form.html')

# Task 2: Frontend Form with MongoDB Atlas


# Submit Form
@app.route('/submit', methods=['POST'])
def submit():
    form_data = dict(request.form)

    if not form_data.get('name') or not form_data.get('email') or not form_data.get('course'):
        return render_template(
            'form.html',
            error="All fields are required!"
        )

    try:
        response = requests.post(
            f"{os.getenv('BACKEND_URL')}/submit",
            json=form_data,
            timeout=10
        )

        if response.status_code == 201:
            return redirect(url_for('success'))

    except requests.RequestException as e:
        return render_template(
            'form.html',
            error=f"Something went wrong: {e}"
        )

# Success Page
@app.route('/success')
def success():
    return render_template('success.html')

# Task 1 : Task 1: JSON API Route
 
# View Data
@app.route('/students')
def view_students():
    try:
        response = requests.get(f"{os.getenv('BACKEND_URL')}/students", timeout=10)
        response.raise_for_status()
        students = response.json()
    except requests.RequestException as e:
        return render_template(
            'form.html',
            error=f"Failed to fetch data: {e}"
        )

    return render_template('view_students.html', students=students)


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=3000, debug=True)
