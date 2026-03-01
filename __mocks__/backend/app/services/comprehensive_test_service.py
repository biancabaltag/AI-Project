"""Service for generating comprehensive tests with chapter selection."""

import random
from . import question_service, nash_equilibrium_service, game_theory_service, csp_backtracking_service
from .ai_types_service import ai_types_service
from .knowledge_representation_service import kr_service

# Map chapters to question types
CHAPTER_MAPPINGS = {
    "curs1_introducere": {
        "name_ro": "Introducere",
        "name_en": "Introduction",
        "types": ["ai_types"]
    },
    "curs2_strategii_neinformate": {
        "name_ro": "Strategii neinformate",
        "name_en": "Uninformed strategies",
        "types": ["search"]
    },
    "curs3_strategii_informate": {
        "name_ro": "Strategii informate",
        "name_en": "Informed strategies",
        "types": ["search"]
    },
    "curs4_csp": {
        "name_ro": "Probleme de satisfacere a restricțiilor",
        "name_en": "Constraint Satisfaction Problems",
        "types": ["csp"]
    },
    "curs5_teoria_jocurilor": {
        "name_ro": "Elemente de teoria jocurilor",
        "name_en": "Game theory elements",
        "types": ["nash", "minimax"]
    },
    "curs6_retele_neuronale": {
        "name_ro": "Rețele neuronale",
        "name_en": "Neural networks",
        "types": []  # Not implemented yet
    },
    "curs7_reinforcement_learning_1": {
        "name_ro": "Reinforcement learning I",
        "name_en": "Reinforcement learning I",
        "types": []  # Not implemented yet
    },
    "curs8_reinforcement_learning_2": {
        "name_ro": "Reinforcement learning II",
        "name_en": "Reinforcement learning II",
        "types": []  # Not implemented yet
    },
    "curs9_reprezentarea_cunoasterii": {
        "name_ro": "Reprezentarea cunoașterii",
        "name_en": "Knowledge representation",
        "types": ["knowledge_representation"]
    },
    "curs10_prelucrarea_limbajului": {
        "name_ro": "Prelucrarea limbajului natural",
        "name_en": "Natural language processing",
        "types": []  # Not implemented yet
    },
    "curs11_retele_bayesiene": {
        "name_ro": "Rețele bayesiene",
        "name_en": "Bayesian networks",
        "types": []  # Not implemented yet
    },
    "curs12_planificare": {
        "name_ro": "Planificare",
        "name_en": "Planning",
        "types": []  # Not implemented yet
    }
}


def get_available_chapters(lang='ro'):
    """
    Get list of all available chapters with implemented questions.

    Returns:
        list: List of dicts with chapter info
    """
    chapters = []
    name_key = 'name_ro' if lang == 'ro' else 'name_en'

    for chapter_key, chapter_data in CHAPTER_MAPPINGS.items():
        chapters.append({
            'key': chapter_key,
            'name': chapter_data[name_key],
            'has_questions': len(chapter_data['types']) > 0,
            'question_types': chapter_data['types']
        })

    return chapters


def generate_comprehensive_test(selected_chapters, num_questions, lang='ro'):
    """
    Generate a comprehensive test with questions from selected chapters.

    Args:
        selected_chapters: list of chapter keys
        num_questions: int, total number of questions to generate
        lang: language code

    Returns:
        dict: Test data with questions
    """
    if not selected_chapters or num_questions <= 0:
        return {"error": "Invalid parameters"}

    # Filter chapters that have questions
    available_types = []
    for chapter_key in selected_chapters:
        if chapter_key in CHAPTER_MAPPINGS:
            available_types.extend(CHAPTER_MAPPINGS[chapter_key]['types'])

    if not available_types:
        return {
            "error": "Selected chapters don't have implemented questions yet",
            "message_ro": "Capitolele selectate nu au încă întrebări implementate",
            "message_en": "Selected chapters don't have implemented questions yet"
        }

    # Generate questions
    questions = []
    for i in range(num_questions):
        # Random type from available
        q_type = random.choice(available_types)

        try:
            if q_type == 'search':
                q = question_service.generate_search_problem_question(lang)
            elif q_type == 'nash':
                q = nash_equilibrium_service.generate_nash_equilibrium_question(
                    lang)
            elif q_type == 'minimax':
                q = game_theory_service.generate_minimax_tree_question(lang)
            elif q_type == 'csp':
                q = csp_backtracking_service.generate_csp_backtracking_question(
                    lang)
            elif q_type == 'ai_types':
                q = ai_types_service.generate_ai_types_question(lang)
            elif q_type == 'knowledge_representation':
                q = kr_service.generate_kr_question(lang)
            else:
                continue

            q['question_number'] = i + 1
            q['chapter_type'] = q_type
            questions.append(q)
        except Exception as e:
            print(f"Error generating question {i+1}: {e}")
            continue

    return {
        'test_id': f"test_{random.randint(1000, 9999)}",
        'num_questions': len(questions),
        'requested_questions': num_questions,
        'selected_chapters': selected_chapters,
        'language': lang,
        'questions': questions
    }
