# AI Question Answering Feature - Implementation Guide

## Overview

This feature enables users to ask questions about AI topics (Game Theory, Search Problems, Constraint Satisfaction) to an intelligent AI assistant. The system validates questions for relevance and generates comprehensive answers.

## Architecture

```
User Question
     ↓
[Frontend - Ask AI Page]
     ↓
[API: /api/ai/validate-question] → Check if question is relevant
     ↓
Is valid? → NO → Show error message
         → YES → Continue
     ↓
[API: /api/ai/answer] → Generate answer using LOCAL MOCK responses
     ↓
[Display Answer with Confidence Score]
```

## Backend Services

### 1. **question_validator_service.py**

Validates if user questions are related to AI topics using TF-IDF similarity.

**Key Features:**
- TF-IDF vectorization against 27 reference questions
- Automatic rejection of non-AI topics (history, sports, etc.)
- Configurable similarity threshold (default: 0.25)
- Returns confidence score (0-1)

**Usage:**
```python
from app.services.question_validator_service import QuestionValidator

validator = QuestionValidator()
is_valid, confidence, reason = validator.validate_question(
    "What is minimax algorithm?",
    threshold=0.25
)
```

### 2. **ai_answer_service.py**

Generates answers to validated questions using ONLY local mock content (no external APIs).

**Key Features:**
- Local-only mock responses for all questions
- Two answer styles: brief (1-2 sentences) or detailed (with examples)
- Deterministic outputs, zero network dependency
- Error handling limited to input validation

**Usage:**
```python
from app.services.ai_answer_service import AIAnswerGenerator

generator = AIAnswerGenerator()
answer = generator.generate_answer(
    question="What is minimax algorithm?",
    answer_type="detailed"
)
```

## API Endpoints

### POST /api/ai/validate-question

Validates if a question is about AI topics.

**Request:**
```json
{
    "question": "What is the minimax algorithm?"
}
```

**Response (Valid):**
```json
{
    "is_valid": true,
    "confidence": 0.856,
    "confidence_level": "High",
    "reason": "Question is related to AI topics",
    "status": "success"
}
```

**Response (Invalid):**
```json
{
    "is_valid": false,
    "confidence": 0.12,
    "confidence_level": "Low",
    "reason": "Question about 'history' is outside AI scope...",
    "status": "success"
}
```

### POST /api/ai/answer

Generates an AI answer to a validated question.

**Request:**
```json
{
    "question": "What is the minimax algorithm?",
    "answer_type": "detailed"
}
```

**Response (Success):**
```json
{
    "question": "What is the minimax algorithm?",
    "answer": "Minimax is a decision-making algorithm...",
    "confidence": 0.856,
    "confidence_level": "High",
    "answer_type": "detailed",
    "status": "success"
}
```

**Response (Invalid Question):**
```json
{
    "error": "Question about 'history' is outside AI scope",
    "status": "invalid_question",
    "confidence": 0.12
}
```

## Frontend UI

### Ask AI Page (/ask-ai)

**Components:**
1. **Question Input** - Large textarea for typing questions
2. **Answer Type Selector** - Radio buttons for brief/detailed responses
3. **Ask AI Button** - Triggers validation and answer generation
4. **Validation Feedback** - Shows if question is relevant (with confidence score)
5. **Answer Display** - Shows AI response with confidence bar
6. **Copy Button** - Easy answer sharing
7. **Error Messages** - Clear feedback for invalid questions

**UX Features:**
- Loading spinner during processing
- Keyboard shortcut: Ctrl+Enter to submit
- Character limit validation
- Real-time feedback
- Responsive design for mobile

## Setup & Configuration

### 1. Install Dependencies

```bash
# Backend
pip install -r backend/requirements-ai.txt

# Frontend (already included)
```

### 2. Configuration

System runs **only in mock mode**. No API keys or external services are used.

Optional:
```bash
QUESTION_SIMILARITY_THRESHOLD=0.25
AI_RATE_LIMIT=10
```

Mock responses cover common topics:
- Minimax algorithm
- Alpha-Beta Pruning
- N-Queens problem
- Nash Equilibrium
- CSP concepts

## Supported Questions

### Game Theory
- "What is the minimax algorithm?"
- "Explain alpha-beta pruning"
- "How does Nash equilibrium work?"
- "What is a dominant strategy?"

### Search Problems
- "How to solve the N-Queens problem?"
- "Explain the Knight's Tour problem"
- "What is the Tower of Hanoi?"
- "How to solve graph coloring?"
- "Explain backtracking algorithm"

### Constraint Satisfaction
- "What is a CSP?"
- "Explain Forward Checking"
- "How does AC-3 work?"
- "What is the MRV heuristic?"

## Validation Logic

**Similarity Threshold:** Default 0.25 (25%)
- Questions below threshold are rejected
- Confidence score indicates relevance level
- Users can see confidence in UI

**Blocked Topics:**
- History, Politics, Sports, Weather, Cooking
- Biology, Geography, Literature, Music, Art
- Medical, Chemical, Legal topics
- Entertainment unrelated to AI

## Error Handling

**Network Errors:**
- Shows user-friendly message
- Suggests restarting API server
- Retryable interface

**Invalid Questions:**
- Clear explanation of why question is out of scope
- Suggestions for relevant topics
- No API call made (saves costs)

**API Errors:**
- Graceful degradation
- Fallback to mock responses in development
- Error logging for debugging

## Performance Notes

- Validation: ~100ms (local TF-IDF)
- Answer generation: ~2-5s (API call)
- Network latency affects response time
- Mock mode: instant (development only)

## Security Considerations

- API keys stored in `.env` (never committed)
- Input validation and sanitization
- Rate limiting configured
- No user data logged or stored
- Questions not persisted unless explicitly saved

## Testing

### Test Validation
```bash
curl -X POST http://localhost:5000/api/ai/validate-question \
  -H "Content-Type: application/json" \
  -d '{"question": "What is minimax?"}'
```

### Test Answer Generation
```bash
curl -X POST http://localhost:5000/api/ai/answer \
  -H "Content-Type: application/json" \
  -d '{"question": "What is minimax?", "answer_type": "detailed"}'
```

## Future Enhancements

1. **Question History** - Save/load previous questions
2. **Follow-up Questions** - Ask clarifying questions
3. **Sources** - Cite source materials
4. **Voting System** - Rate answer usefulness
5. **Multi-language** - Support more languages
6. **Caching** - Cache common question answers
7. **Analytics** - Track most asked questions
8. **Custom Models** - Fine-tune on course materials

## Troubleshooting

**Problem: "Cannot connect to server"**
- Ensure Flask backend is running: `python backend/run.py`
- Check port 5000 is not blocked

**Problem: "Network error"**
- Verify backend is running locally
- Internet is not required for mock mode

**Problem: "Question format invalid"**
- Ask questions in English
- Include at least 10 characters
- Be specific about the topic

**Problem: "No confidence level shown"**
- Ensure validator threshold is configured (QUESTION_SIMILARITY_THRESHOLD)
- Backend returns confidence even in mock mode
