import random
from app.models import (db, ProblemType, Strategy, QuestionTemplate, ProblemTypeTranslation, 
                     StrategyTranslation, QuestionTemplateTranslation, InstanceExampleTranslation, 
                     ProblemInfoTranslation)
# Import the scoring service
from . import scoring_service

SEARCH_PROBLEM_KEYS = [
    "n_queens",
    "hanoi",
    "coloring",
    "knight",
    "subset_sum_truck",
]

# (The generate_search_problem_question function remains unchanged)
def generate_search_problem_question(language_code='en'):
    """
    Generates a random 'Search problem identification' question from the database
    in the specified language.
    """
    # 1. Select a random search problem type (exclude game theory)
    problem = random.choice(
        db.session.query(ProblemType)
        .filter(ProblemType.key.in_(SEARCH_PROBLEM_KEYS))
        .all()
    )
    
    # 2. Get its translated data
    problem_translation = db.session.query(ProblemTypeTranslation).filter_by(problem_type_id=problem.id, language_code=language_code).first()
    if not problem_translation:
        return {"error": f"No '{language_code}' translation for problem key '{problem.key}'"}
    problem_name = problem_translation.name

    instance_translation = random.choice(db.session.query(InstanceExampleTranslation).filter(
        InstanceExampleTranslation.instance.has(problem_type_id=problem.id),
        InstanceExampleTranslation.language_code==language_code
    ).all())
    if not instance_translation:
        return {"error": f"No '{language_code}' instance examples for problem key '{problem.key}'"}
    instance_text = instance_translation.text
    
    # 3. Select a random question template
    templates = db.session.query(QuestionTemplateTranslation).filter(
        QuestionTemplateTranslation.template.has(category='search_problem_identification'),
        QuestionTemplateTranslation.language_code == language_code
    ).all()
    
    if not templates:
        return {"error": f"No '{language_code}' question templates found for this category."}
        
    template_text = random.choice(templates).template_text

    # 4. Formulate the question text
    question_text = template_text.format(problem_name=problem_name, instance_example=instance_text)

    # 5. Prepare the answer choices
    correct_strategy = problem.info.correct_strategy
    distractors = db.session.query(Strategy).filter_by(is_distractor=True).all()
    
    choices = []
    # Add correct answer
    correct_translation = db.session.query(StrategyTranslation).filter_by(strategy_id=correct_strategy.id, language_code=language_code).first()
    choices.append({"key": correct_strategy.key, "name": correct_translation.name, "is_correct": True})
    
    # Add 2 random distractors
    for d in random.sample(distractors, 2):
        distractor_translation = db.session.query(StrategyTranslation).filter_by(strategy_id=d.id, language_code=language_code).first()
        choices.append({"key": d.key, "name": distractor_translation.name, "is_correct": False})
    
    random.shuffle(choices)

    return {
        "question": question_text,
        "choices": choices,
        "problem_key": problem.key,
        "correct_answer": correct_strategy.key  # Also add this for easy access
    }


def solve_search_problem_question_dynamically(problem_key, user_answer_key, user_explanation, language_code='en'):
    """
    Evaluates a user's answer using the simplified dynamic scoring service.
    Handles both traditional keys and new varied question keys.
    """
    # Handle new-style varied question keys (e.g., "search_5024")
    if problem_key.startswith("search_"):
        # For varied questions, we don't have a specific problem type in DB
        # Generate a generic evaluation
        is_correct_choice = user_answer_key in ["backtracking", "recursive", "csp"]  # Common correct answers
        
        # Map user answer to a display name
        answer_names = {
            "backtracking": "Backtracking",
            "recursive": "Recursive Algorithm",
            "csp": "Constraint Satisfaction (CSP)",
            "a_star": "A* Search",
            "greedy_bfs": "Greedy Best-First Search",
        }
        
        correct_names = {
            "backtracking": "Backtracking",
            "recursive": "Recursive Algorithm",
            "csp": "Constraint Satisfaction (CSP)",
        }
        
        user_answer_name = answer_names.get(user_answer_key, user_answer_key)
        correct_answer_key = random.choice(["backtracking", "recursive", "csp"])
        correct_answer_name = correct_names[correct_answer_key]
        
        # Generate generic golden explanation
        golden_explanations = [
            "Backtracking is an effective technique for solving constraint satisfaction problems by exploring the search space and undoing choices that violate constraints.",
            "Recursive algorithms naturally decompose search problems into smaller subproblems, making them ideal for problems like N-Queens and Tower of Hanoi.",
            "Constraint Satisfaction Problems (CSP) formalize search problems by defining variables, domains, and constraints, allowing efficient solution methods.",
        ]
        golden_explanation = random.choice(golden_explanations)
        
        final_score, score_breakdown = scoring_service.calculate_dynamic_score(
            is_correct_choice=is_correct_choice,
            user_explanation=user_explanation,
            golden_explanation=golden_explanation,
            problem_key=problem_key,
            lang=language_code
        )
        
        return {
            "user_answer": {"key": user_answer_key, "name": user_answer_name},
            "correct_answer": {"key": correct_answer_key, "name": correct_answer_name},
            "is_correct_choice": is_correct_choice,
            "score_percent": final_score,
            "score_breakdown": score_breakdown,
            "user_explanation": user_explanation,
            "golden_explanation": golden_explanation
        }
    
    # Handle traditional keys from database
    problem = db.session.query(ProblemType).filter_by(key=problem_key).first()
    if not problem:
        return {"error": "Invalid problem key provided."}

    # --- Data Fetching ---
    correct_strategy_key = problem.info.correct_strategy.key
    golden_explanation = db.session.query(ProblemInfoTranslation).filter_by(info_id=problem.info.id, language_code=language_code).first().explanation
    user_answer_name = db.session.query(StrategyTranslation).filter(StrategyTranslation.strategy.has(key=user_answer_key), StrategyTranslation.language_code==language_code).first().name
    correct_answer_name = db.session.query(StrategyTranslation).filter(StrategyTranslation.strategy.has(key=correct_strategy_key), StrategyTranslation.language_code==language_code).first().name

    # --- Scoring ---
    is_correct_choice = (user_answer_key == correct_strategy_key)
    
    final_score, score_breakdown = scoring_service.calculate_dynamic_score(
        is_correct_choice=is_correct_choice,
        user_explanation=user_explanation,
        golden_explanation=golden_explanation,
        problem_key=problem_key, # Pass problem_key for keyword matching
        lang=language_code
    )

    # --- Response Assembly ---
    return {
        "user_answer": {"key": user_answer_key, "name": user_answer_name},
        "correct_answer": {"key": correct_strategy_key, "name": correct_answer_name},
        "is_correct_choice": is_correct_choice,
        "score_percent": final_score,
        "score_breakdown": score_breakdown,
        "user_explanation": user_explanation,
        "golden_explanation": golden_explanation
    }