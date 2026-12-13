# Flask_and_MongoDB

A beginner-friendly web application built using **Python Flask and MongoDB**, demonstrating backend development, REST API integration, database connectivity, and dynamic HTML templating using Jinja2.

This project is part of my journey to learn Python Flask, MongoDB, and backend development.

# Flask and MongoDB Project

## Project Description

This project demonstrates how to build a web application using Python Flask and MongoDB with a separate Backend and Frontend architecture.

The Backend handles database operations and API requests, while the Frontend manages user interactions and displays dynamic content.

## Technologies Used

### Backend
- Python
- Flask
- PyMongo
- MongoDB
- Python-dotenv
- REST API

### Frontend
- Python
- Flask
- Jinja2
- HTML
- CSS
- JavaScript

## Project Structure

```text
Flask_and_MongoDB/
│
├── backend/
│   ├── app.py
│   ├── requirements.txt
│   ├── .env
│   └── database/
│
├── frontend/
│   ├── app.py
│   ├── requirements.txt
│   ├── templates/
│   └── static/
│
├── .gitignore
└── README.md
```

## Installation

### 1. Clone the Repository

```bash
git clone https://github.com/Ammusingh/Flask_and_MongoDB.git

cd Flask_and_MongoDB
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate Virtual Environment

**Windows:**

```bash
venv\Scripts\activate
```

### 4. Install Backend Dependencies

```bash
cd backend

pip install -r requirements.txt
```

### 5. Configure Environment Variables

Create a `.env` file inside the backend directory.

```env
MONGO_URI=your_mongodb_connection_string
```

Replace the value with your actual MongoDB connection string.

### 6. Run Backend Application

```bash
python app.py
```

### 7. Install Frontend Dependencies

Open a new terminal from the project root directory.

```bash
cd frontend

pip install -r requirements.txt
```

### 8. Run Frontend Application

```bash
python app.py
```

**Note:** Backend and Frontend applications should run simultaneously in separate terminals.

## Features

- Flask-based Backend
- MongoDB Database Integration
- REST API Communication
- Dynamic HTML Rendering using Jinja2
- Separate Backend and Frontend Structure
- Environment Variable Configuration

## GitHub Repository

https://github.com/Ammusingh/Flask_and_MongoDB

## Screenshots

Application screenshots are included in the project documentation.

## Author

**Aman Rawat**
