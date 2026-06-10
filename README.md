TheraRoast AI – AI Roast Therapy Platform
Overview

TheraRoast AI is an AI-powered entertainment platform that generates contextual Malayalam Gen-Z style roast responses based on user emotions and situations.

The application uses Google Gemini API and prompt engineering to generate personalized roast-style counselling responses in a conversational Malayalam + English format.

Users can enter their name, select gender preference, describe their situation, and receive AI-generated roast responses with humor and motivational elements.

Features
AI-generated Malayalam roast responses
Personalized contextual interaction
Gemini API integration
Gen-Z conversational response style
Dynamic prompt engineering
Responsive UI
Copy response functionality
Real-time response generation
Technologies Used
Frontend
HTML5
CSS3
JavaScript
Backend
Python
Django
AI Integration
Google Gemini API
Concepts Used
Prompt Engineering
API Integration
Dynamic Content Rendering
Responsive Web Design
Project Workflow
User enters:
Name
Gender
Problem/Situation
Frontend sends request to Django backend.
Backend generates a dynamic prompt.
Gemini API processes the prompt.
AI-generated roast response is returned and displayed to the user.
Project Structure
TheraRoast-AI/
│── drama_bureau/
│── roast/
│   │── templates/
│   │── static/
│   │── views.py
│   │── urls.py
│── manage.py
│── requirements.txt
Installation
Clone Repository
git clone <repository-link>
cd theraroast-ai
Create Virtual Environment
python -m venv venv
Activate Environment

Windows

venv\Scripts\activate
Install Dependencies
pip install -r requirements.txt
Configure API Key

In settings.py:

GEMINI_API_KEY = "your_api_key"
Run Project
python manage.py runserver

Open:

http://127.0.0.1:8000/
Future Improvements
Voice-based interaction
Multiple roast modes
Emotion-based responses
Mood detection
Multilingual support
Author

Archana
B.Tech Computer Science Engineering