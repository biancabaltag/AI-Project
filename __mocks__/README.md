# AI-Project

SmarTest AI Evaluator - A comprehensive exam questions platform for AI and Computer Science topics.

## Features

### Pages and Routes
- **Home Page** (`/`) - Search Problem Identification questions
- **Minimax Questions** (`/questions/minimax`) - Minimax and Alpha-Beta Pruning exam questions

### Minimax Questions Page

The Minimax Questions page provides a comprehensive interface for practicing and testing knowledge of Minimax algorithm and Alpha-Beta Pruning concepts.

#### Features:
- **Multiple Question Types**:
  - Multiple Choice Questions (MCQ) with radio button selection
  - Open-ended questions with text area input
  - Coding questions with styled code editor

- **Filtering and Navigation**:
  - Filter by difficulty (Easy, Medium, Hard)
  - Filter by question type (MCQ, Open-ended, Coding)
  - Language selection (English, Romanian)
  - Refresh questions to load new content

- **Interactive Features**:
  - Real-time answer selection
  - Submit and check answers functionality
  - Immediate feedback on correctness
  - Display of correct answers and explanations
  - Score calculation and display

- **User Experience**:
  - Loading states during API calls
  - Error handling with retry functionality
  - Empty state when no questions match filters
  - Responsive design for desktop and mobile
  - Full keyboard navigation support
  - ARIA attributes for accessibility

#### Components:

**Question Card**
- Topic and subtopic labels
- Difficulty badge (color-coded)
- Question type badge
- Question text
- Answer input (varies by question type)
- Feedback section (shown after submission)

**Filters**
- Difficulty selector
- Question type selector
- Language selector
- Refresh button

**Results Display**
- Overall score percentage
- Number of correct answers
- Individual question feedback
- Correct answer explanations

## Project Structure

```
AI-Project/
├── frontend/
│   ├── index.html              # Main HTML file with navigation
│   ├── app.js                  # Main application logic and routing
│   ├── router.js               # Client-side routing system
│   ├── minimax-questions.js    # Minimax questions page component
│   ├── notifications.js        # Notification system for user feedback
│   └── style.css               # Comprehensive styles
├── __tests__/
│   └── minimax-questions.test.js  # Tests for minimax page
├── package.json                # Project dependencies and scripts
├── jest.config.js              # Jest testing configuration
└── README.md                   # This file
```

## Getting Started

### Installation

```bash
# Install dependencies
npm install
```

### Development

```bash
# Start development server
npm start

# The app will be available at http://localhost:8080
```

### Testing

```bash
# Run tests
npm test

# Run tests with coverage
npm test -- --coverage
```

### Building

```bash
# Build for production
npm run build

# Output will be in the build/ directory
```

## Backend API

The frontend expects a backend API at `http://127.0.0.1:5000/api` with the following endpoints:

### Minimax Questions
- `GET /api/questions?topic=minimax&lang=en` - Fetch minimax questions
  - Query params:
    - `topic`: "minimax"
    - `lang`: "en" or "ro"
  - Returns: Array of question objects

### Expected Question Object Format:
```json
{
  "topic": "minimax",
  "subtopic": "alpha-beta",
  "difficulty": "medium",
  "type": "mcq",
  "question": "What is alpha-beta pruning?",
  "choices": [
    {"key": "A", "name": "Option A text"},
    {"key": "B", "name": "Option B text"}
  ],
  "correct_answer": "A",
  "explanation": "Explanation text"
}
```

### Answer Validation (Future Enhancement)
For production deployment, implement a backend endpoint:
- `POST /api/questions/validate` - Validate user answers
  - Request body:
    ```json
    {
      "answers": [
        {"questionId": "q1", "userAnswer": "A"},
        {"questionId": "q2", "userAnswer": "B"}
      ]
    }
    ```
  - Response:
    ```json
    {
      "results": [
        {"questionId": "q1", "isCorrect": true, "explanation": "..."},
        {"questionId": "q2", "isCorrect": false, "correctAnswer": "C", "explanation": "..."}
      ],
      "score": 50
    }
    ```

## User Experience Features

### Notification System
The application includes a custom notification system that provides better UX than native browser alerts:
- **Success notifications** (green) - Quiz completion, successful actions
- **Error notifications** (red) - API failures, validation errors
- **Warning notifications** (orange) - User action required
- **Info notifications** (blue) - General information

Notifications are:
- Non-blocking and auto-dismiss after 5 seconds
- Dismissible by clicking the × button
- Accessible with ARIA attributes
- Positioned in the top-right corner (responsive on mobile)
- Animated with smooth slide-in/out transitions

## Accessibility

The application follows accessibility best practices:
- Semantic HTML elements
- ARIA attributes where needed
- Full keyboard navigation
- Focus indicators
- Screen reader compatible
- Responsive design for all screen sizes

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)

## Recent Changes (v1.1)

### Backend Improvements
- **1500+ Diverse Questions**: Varied question generation (Search, Game Theory, CSP) - each call generates a different question
- **Bilingual Support**: Full English + Romanian translations for all questions and choices
- **Scoring Fix**: Replaced SentenceTransformer with Jaccard similarity - no more 500 errors
- **New Services**: 
  - `varied_questions_service.py` - Generates diverse questions with templates + data pools
  - `game_theory_service.py` - Handles both legacy and new question key formats
- **API Updates**: `/api/questions/generate/varied-*` endpoints with `?lang=en` or `?lang=ro` parameter

### Frontend Integration
- Updated to use new varied endpoints
- Language parameter support for bilingual display

## Setup & Run

```bash
# Backend
cd backend
python seed_db.py  # Populate database with translations
python run.py      # Start Flask server (runs on http://localhost:5000)

# Frontend
# Open frontend/index.html in browser or use a local server
```

## Contributing

1. Create a feature branch from `frontend-master`
2. Make your changes
3. Ensure all tests pass
4. Submit a pull request targeting `frontend-master`

## License

See LICENSE file for details.
