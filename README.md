# Medical Chatbot

An experimental medical image and voice assistant with a Python/Gradio interface and a React frontend.

## Features

- Upload or capture a medical image.
- Record a voice description of the issue.
- Generate a plain-language response with Groq.
- Read the response aloud with text-to-speech.

## Project Structure

```text
brain_doctor.py      Python Gradio image and voice application
backend/server.js    Express upload proxy on port 4000
frontend/            React client
Pipfile              Python dependencies
```

## Requirements

- Python 3.13 and Pipenv
- Node.js and npm
- A Groq API key

## Python App Setup

Install the Python dependencies:

```bash
pipenv install
```

Set the Groq API key before starting the app.

PowerShell:

```powershell
$env:GROQ_API_KEY = "your-groq-api-key"
pipenv run python brain_doctor.py
```

The Gradio interface will print its local URL when it starts.

## React App Setup

Install and start the frontend:

```bash
cd frontend
npm install
npm start
```

The React app expects the Express server at `http://localhost:4000`.

## Express Backend

From the repository root, start the upload proxy with:

```bash
node backend/server.js
```

The proxy accepts image uploads at `POST /analyze` and forwards them to an analysis service at `http://127.0.0.1:5000/analyze`.

## Important Note

This project is for experimentation and education only. It does not provide medical diagnoses or replace a qualified healthcare professional. Do not use it for emergencies or treatment decisions.