# Backend

## Requirements
In order to fulfill python lib requirements run the following command from the backend folder: 
```bash
pip install -r requirements.txt
```

## Database Setup

To populate the database with all data (search problem questions, keywords, and exam questions), run:
```bash
python seed_db.py
```
From the `/backend` directory. This will seed the database with:
- Search problem identification questions and templates
- Problem keywords for multiple languages
- 26 exam questions covering minimax and alpha-beta pruning
  - Multiple difficulty levels (easy, medium, hard)
  - Multiple question types (mcq, open-ended, coding)

## Running the Backend
In order to run the backend: 
```bash
python run.py
```
From the same `/backend` directory

## API Documentation

See [API_DOCUMENTATION.md](./API_DOCUMENTATION.md) for detailed information about the exam questions API endpoints.

### Available Endpoints

#### Search Problem Identification
- `GET /api/questions/generate/search-problem-identification` - Generate a search problem question
- `POST /api/questions/solve/search-problem-identification` - Submit and evaluate an answer

#### Exam Questions
- `GET /api/exam-questions` - Retrieve exam questions with optional filters
- `GET /api/exam-questions/<id>` - Get a specific question by ID
- `GET /api/exam-questions/<id>/answer` - Get correct answer for a question (protected)