"""
Question Validator Service - validates if user questions are related to AI topics
Uses TF-IDF similarity against training questions about Game Theory, Search, and CSP
"""

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np


class QuestionValidator:
    """Validates user questions against AI topic scope"""

    # Reference questions that define our AI scope
    REFERENCE_QUESTIONS = [
        # Game Theory Questions
        "What is the minimax algorithm?",
        "Explain alpha-beta pruning strategy",
        "How does Nash equilibrium work in game theory?",
        "Solve the game tree using minimax",
        "What is the difference between minimax and alpha-beta?",
        "How to apply alpha-beta pruning to a game tree?",
        "Explain zero-sum games in game theory",
        "What is a dominant strategy in game theory?",

        # Search Problems
        "How to solve the N-Queens problem?",
        "Explain the Knight's Tour problem",
        "What is the Tower of Hanoi problem?",
        "Solve graph coloring problem",
        "What is backtracking in search?",
        "How to find a Hamiltonian path?",
        "Explain depth-first search",
        "What is breadth-first search?",
        "How to use A* algorithm for pathfinding?",

        # Constraint Satisfaction
        "What is a Constraint Satisfaction Problem?",
        "Explain backtracking with constraint propagation",
        "How does Forward Checking work?",
        "What is Arc Consistency AC-3?",
        "Explain the Minimum Remaining Values heuristic",
        "How to solve CSP with backtracking?",
        "What is constraint propagation?",
    ]

    # Topics explicitly out of scope
    INVALID_TOPICS = [
        "history", "politics", "sports", "weather", "cooking",
        "biology", "geography", "literature", "music", "art",
        "economics", "law", "medicine", "chemistry", "physics",
        "social", "culture", "religion", "entertainment",
        "stefan cel mare", "vlad", "romanian history"
    ]

    def __init__(self):
        """Initialize TF-IDF vectorizer and fit to reference questions"""
        self.vectorizer = TfidfVectorizer(
            stop_words='english',
            lowercase=True,
            max_features=100
        )
        self.reference_vectors = self.vectorizer.fit_transform(
            self.REFERENCE_QUESTIONS)

    def validate_question(self, user_question, threshold=0.25):
        """
        Validates if question is related to AI topics

        Args:
            user_question (str): User's question
            threshold (float): Minimum similarity score (0-1)

        Returns:
            tuple: (is_valid: bool, confidence: float, reason: str)
        """

        # Sanity checks
        if not user_question or len(user_question.strip()) < 10:
            return False, 0.0, "Question too short. Please provide more details."

        # Check against invalid topics
        question_lower = user_question.lower()
        for invalid_topic in self.INVALID_TOPICS:
            if invalid_topic in question_lower:
                return False, 0.0, f"Question about '{invalid_topic}' is outside AI scope. Try asking about Game Theory, Search Problems, or Constraint Satisfaction."

        # Calculate similarity with reference questions using TF-IDF
        try:
            user_vector = self.vectorizer.transform([user_question])
            similarities = cosine_similarity(
                user_vector, self.reference_vectors)[0]
            max_similarity = float(np.max(similarities))

            if max_similarity >= threshold:
                return True, max_similarity, "Question is related to AI topics"
            else:
                return False, max_similarity, "Question seems unrelated to AI topics (Game Theory, Search, CSP)"

        except Exception as e:
            return False, 0.0, f"Validation error: {str(e)}"

    def get_confidence_level(self, confidence: float) -> str:
        """Convert confidence score to human-readable level"""
        if confidence >= 0.7:
            return "High"
        elif confidence >= 0.4:
            return "Medium"
        else:
            return "Low"
