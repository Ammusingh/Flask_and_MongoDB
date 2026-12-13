
from flask import Flask, jsonify, render_template, request, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv
import json
import os

load_dotenv()
app = Flask(__name__)

# MongoDB Connection
client = MongoClient(
    os.getenv("MONGO_URI"),
    serverSelectionTimeoutMS=5000
)

db          = client["student_db"]
collection  = db["students"]


# Submit Form
@app.route('/submit', methods=['POST'])
def submit():

    try:
        client.admin.command('ping')
        form_data = dict(request.json)
        collection.insert_one(form_data)

        return jsonify({
            "message": "Data saved successfully"
        }), 201

    except Exception as e:
        return render_template(
            'form.html',
            error=f"Something went wrong: {e}"
        )


# View Data
@app.route('/students')
def get_students():
    students = list(collection.find())

    for student in students:
        student['_id'] = str(student['_id'])  

    return jsonify(students)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=8080, debug=True)
