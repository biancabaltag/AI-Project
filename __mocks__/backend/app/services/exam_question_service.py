"""
Service layer for handling exam questions (minimax, alpha-beta pruning, etc.)
"""
from app.models import db, Question
from sqlalchemy import and_


def get_questions(topic=None, subtopic=None, difficulty=None, question_type=None, limit=None):
    """
    Retrieve questions from the database with optional filters.
    
    Args:
        topic (str, optional): Filter by topic (e.g., "minimax")
        subtopic (str, optional): Filter by subtopic (e.g., "alpha-beta")
        difficulty (str, optional): Filter by difficulty (easy, medium, hard)
        question_type (str, optional): Filter by question type (mcq, open-ended, coding)
        limit (int, optional): Maximum number of questions to return
        
    Returns:
        list: List of Question objects matching the filters
    """
    query = Question.query
    
    # Apply filters
    if topic:
        query = query.filter(Question.topic == topic)
    if subtopic:
        query = query.filter(Question.subtopic == subtopic)
    if difficulty:
        query = query.filter(Question.difficulty == difficulty)
    if question_type:
        query = query.filter(Question.question_type == question_type)
    
    # Apply limit if specified
    if limit:
        query = query.limit(limit)
    
    return query.all()


def get_question_by_id(question_id):
    """
    Retrieve a single question by ID.
    
    Args:
        question_id (int): The question ID
        
    Returns:
        Question: The question object or None if not found
    """
    return Question.query.get(question_id)


def validate_question_filters(difficulty=None, question_type=None):
    """
    Validate question filter parameters.
    
    Args:
        difficulty (str, optional): Difficulty level to validate
        question_type (str, optional): Question type to validate
        
    Returns:
        tuple: (is_valid, error_message)
    """
    valid_difficulties = ['easy', 'medium', 'hard']
    valid_question_types = ['mcq', 'open-ended', 'coding']
    
    if difficulty and difficulty not in valid_difficulties:
        return False, f"Invalid difficulty. Must be one of: {', '.join(valid_difficulties)}"
    
    if question_type and question_type not in valid_question_types:
        return False, f"Invalid question_type. Must be one of: {', '.join(valid_question_types)}"
    
    return True, None
