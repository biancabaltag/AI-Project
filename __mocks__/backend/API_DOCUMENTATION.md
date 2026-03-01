# API Documentation - Exam Questions

This document describes the exam questions API endpoints for retrieving MINIMAX and ALPHA-BETA PRUNING questions.

## Question Schema

The `Question` model represents an exam question with the following fields:

```json
{
  "id": 1,
  "topic": "minimax",
  "subtopic": "basics",
  "difficulty": "easy",
  "question_type": "mcq",
  "prompt": "What is the primary purpose of the Minimax algorithm?",
  "options": [
    "To find the shortest path in a graph",
    "To optimize decision-making in two-player games",
    "To sort data efficiently",
    "To compress files"
  ],
  "metadata": {
    "explanation": "Minimax is a decision-making algorithm used in two-player games..."
  }
}
```

### Field Descriptions

- **id** (integer): Unique identifier for the question
- **topic** (string): Main topic (e.g., "minimax", "alpha-beta")
- **subtopic** (string): Sub-topic (e.g., "basics", "tree-evaluation", "implementation")
- **difficulty** (string): Difficulty level - one of: "easy", "medium", "hard"
- **question_type** (string): Question format - one of: "mcq", "open-ended", "coding"
- **prompt** (text): The question text
- **options** (JSON array): Answer options (for MCQ questions, null otherwise)
- **metadata** (JSON object): Additional information like explanations, tree structures, etc.
- **correct_answer** (text): The correct answer (only returned on protected endpoint)

## Endpoints

### 1. Get Exam Questions

Retrieve a list of exam questions with optional filtering.

**Endpoint:** `GET /api/exam-questions`

**Query Parameters:**
- `topic` (string, optional): Filter by topic (default: "minimax")
- `subtopic` (string, optional): Filter by subtopic
- `difficulty` (string, optional): Filter by difficulty ("easy", "medium", "hard")
- `question_type` (string, optional): Filter by type ("mcq", "open-ended", "coding")
- `limit` (integer, optional): Maximum number of questions to return

**Response:**
```json
{
  "count": 2,
  "questions": [
    {
      "id": 1,
      "topic": "minimax",
      "subtopic": "basics",
      "difficulty": "easy",
      "question_type": "mcq",
      "prompt": "What is the primary purpose of the Minimax algorithm?",
      "options": ["...", "...", "..."],
      "metadata": {...}
    }
  ]
}
```

**Example Requests:**

```bash
# Get all minimax questions
curl http://localhost:5000/api/exam-questions?topic=minimax

# Get only easy questions
curl http://localhost:5000/api/exam-questions?topic=minimax&difficulty=easy

# Get MCQ questions only
curl http://localhost:5000/api/exam-questions?topic=minimax&question_type=mcq

# Get 5 alpha-beta questions
curl http://localhost:5000/api/exam-questions?topic=alpha-beta&limit=5

# Get medium difficulty tree-evaluation questions
curl http://localhost:5000/api/exam-questions?topic=minimax&subtopic=tree-evaluation&difficulty=medium
```

**Error Responses:**

```json
// Invalid difficulty
{
  "error": "Invalid difficulty. Must be one of: easy, medium, hard"
}

// Invalid question_type
{
  "error": "Invalid question_type. Must be one of: mcq, open-ended, coding"
}

// Invalid limit
{
  "error": "Limit must be a positive integer"
}
```

### 2. Get Question by ID

Retrieve a specific question by its ID (without correct answer).

**Endpoint:** `GET /api/exam-questions/<question_id>`

**Path Parameters:**
- `question_id` (integer): The question ID

**Response:**
```json
{
  "id": 1,
  "topic": "minimax",
  "subtopic": "basics",
  "difficulty": "easy",
  "question_type": "mcq",
  "prompt": "What is the primary purpose of the Minimax algorithm?",
  "options": [
    "To find the shortest path in a graph",
    "To optimize decision-making in two-player games",
    "To sort data efficiently",
    "To compress files"
  ],
  "metadata": {
    "explanation": "Minimax is a decision-making algorithm..."
  }
}
```

**Example Request:**
```bash
curl http://localhost:5000/api/exam-questions/1
```

**Error Response:**
```json
{
  "error": "Question not found"
}
```

### 3. Get Question Answer (Protected)

Retrieve the correct answer for a specific question.

**Endpoint:** `GET /api/exam-questions/<question_id>/answer`

**Path Parameters:**
- `question_id` (integer): The question ID

**Response:**
```json
{
  "id": 1,
  "topic": "minimax",
  "subtopic": "basics",
  "difficulty": "easy",
  "question_type": "mcq",
  "prompt": "What is the primary purpose of the Minimax algorithm?",
  "options": ["...", "...", "...", "..."],
  "metadata": {...},
  "correct_answer": "1"
}
```

**Example Request:**
```bash
curl http://localhost:5000/api/exam-questions/1/answer
```

**Error Response:**
```json
{
  "error": "Question not found"
}
```

**Note:** In a production environment, this endpoint should be protected with authentication and authorization middleware. Currently, it's accessible without authentication for development purposes.

## Question Categories

### Topics Covered

1. **minimax** - Questions about the Minimax algorithm
2. **alpha-beta** - Questions about Alpha-Beta pruning

### Subtopics

- **basics** - Fundamental concepts
- **tree-evaluation** - Tree evaluation and calculation questions
- **implementation** - Implementation and pseudocode questions
- **pruning** - Pruning techniques (alpha-beta)
- **complexity** - Time and space complexity
- **optimization** - Optimization strategies
- **game-theory** - Game theory concepts
- **limitations** - Algorithm limitations

### Difficulty Levels

- **easy** - Basic conceptual questions
- **medium** - Intermediate problem-solving questions
- **hard** - Advanced analysis and optimization questions

### Question Types

- **mcq** - Multiple choice questions with options array
- **open-ended** - Text-based answer questions
- **coding** - Implementation/pseudocode questions

## Usage Examples

### Frontend Integration

```javascript
// Fetch questions for a quiz
async function fetchQuizQuestions(topic, difficulty, limit) {
  const response = await fetch(
    `/api/exam-questions?topic=${topic}&difficulty=${difficulty}&limit=${limit}`
  );
  const data = await response.json();
  return data.questions;
}

// Check answer
async function checkAnswer(questionId) {
  const response = await fetch(`/api/exam-questions/${questionId}/answer`);
  const data = await response.json();
  return data.correct_answer;
}

// Example: Create a minimax quiz with 10 easy questions
const questions = await fetchQuizQuestions('minimax', 'easy', 10);
```

### Practice Exam Generator

```python
import requests

def generate_practice_exam(topic, num_questions_per_difficulty):
    """Generate a practice exam with mixed difficulty levels."""
    exam = []
    
    for difficulty in ['easy', 'medium', 'hard']:
        response = requests.get(
            'http://localhost:5000/api/exam-questions',
            params={
                'topic': topic,
                'difficulty': difficulty,
                'limit': num_questions_per_difficulty
            }
        )
        data = response.json()
        exam.extend(data['questions'])
    
    return exam

# Generate an exam with 5 questions of each difficulty
exam = generate_practice_exam('minimax', 5)
print(f"Generated exam with {len(exam)} questions")
```

## Seeding Data

To populate the database with all data (including exam questions):

```bash
cd backend
python seed_db.py
```

This will seed the database with:
- Search problem identification questions and templates
- Problem keywords for multiple languages
- 26 exam questions covering minimax and alpha-beta pruning
  - Multiple difficulty levels (easy, medium, hard)
  - Multiple question types (mcq, open-ended, coding)
  - Various subtopics (basics, tree-evaluation, implementation, etc.)
