from flask import Blueprint, jsonify, request, send_file
from .services import exam_question_service, game_theory_service, question_service, varied_questions_service, nash_equilibrium_service, csp_backtracking_service
from .services.question_validator_service import QuestionValidator
from .services.ai_answer_service import AIAnswerGenerator
from .services.ai_calculator_service import ai_calculator
from .services.pdf_service import generate_question_pdf, generate_evaluation_pdf
from .services.pdf_parser_service import extract_text_from_pdf, parse_answer_from_text, validate_pdf_upload
from .services import comprehensive_test_service
from .services.ai_types_service import ai_types_service
from .services.knowledge_representation_service import kr_service

api_blueprint = Blueprint('api', __name__, url_prefix='/api')


# --- AI Types Endpoints ---

@api_blueprint.route('/questions/generate/ai-types', methods=['GET'])
def generate_ai_types_question():
    """
    Endpoint to generate a new AI Types classification question.
    Accepts a 'lang' query parameter ('en' or 'ro'). Defaults to 'en'.
    """
    lang = request.args.get('lang', 'en')
    if lang not in ['en', 'ro']:
        return jsonify({"error": "Unsupported language. Use 'en' or 'ro'."}), 400

    question_data = ai_types_service.generate_ai_types_question(
        language_code=lang)
    if "error" in question_data:
        return jsonify(question_data), 404
    return jsonify(question_data)


@api_blueprint.route('/questions/solve/ai-types', methods=['POST'])
def solve_ai_types_question():
    """
    Endpoint to evaluate a user's AI Types answer.
    Expects 'question_key', 'user_answer_key', and 'user_explanation'.
    """
    data = request.get_json()
    if not data or 'question_key' not in data or 'user_answer_key' not in data:
        return jsonify({"error": "Missing 'question_key' or 'user_answer_key' in request body"}), 400

    question_key = data['question_key']
    user_answer_key = data['user_answer_key']
    user_explanation = data.get('user_explanation', '')

    lang = data.get('lang', 'en')
    if lang not in ['en', 'ro']:
        lang = 'en'

    result = ai_types_service.evaluate_ai_types_answer(
        question_key=question_key,
        user_answer_key=user_answer_key,
        user_explanation=user_explanation,
        language_code=lang
    )

    if "error" in result:
        return jsonify(result), 404

    return jsonify(result)


# --- Knowledge Representation Endpoints ---

@api_blueprint.route('/questions/generate/knowledge-representation', methods=['GET'])
def generate_kr_question():
    """
    Endpoint to generate a new Knowledge Representation question.
    Accepts a 'lang' query parameter ('en' or 'ro'). Defaults to 'en'.
    """
    lang = request.args.get('lang', 'en')
    if lang not in ['en', 'ro']:
        return jsonify({"error": "Unsupported language. Use 'en' or 'ro'."}), 400

    question_data = kr_service.generate_kr_question(language_code=lang)
    if "error" in question_data:
        return jsonify(question_data), 404
    return jsonify(question_data)


@api_blueprint.route('/questions/solve/knowledge-representation', methods=['POST'])
def solve_kr_question():
    """
    Endpoint to evaluate a user's Knowledge Representation answer.
    Expects 'question_key', 'user_answer_key', and 'user_explanation'.
    """
    data = request.get_json()
    if not data or 'question_key' not in data or 'user_answer_key' not in data:
        return jsonify({"error": "Missing 'question_key' or 'user_answer_key' in request body"}), 400

    question_key = data['question_key']
    user_answer_key = data['user_answer_key']
    user_explanation = data.get('user_explanation', '')

    lang = data.get('lang', 'en')
    if lang not in ['en', 'ro']:
        lang = 'en'

    result = kr_service.evaluate_kr_answer(
        question_key=question_key,
        user_answer_key=user_answer_key,
        user_explanation=user_explanation,
        language_code=lang
    )

    if "error" in result:
        return jsonify(result), 404

    return jsonify(result)


# --- Search Problem Identification Endpoints ---

@api_blueprint.route('/questions/generate/search-problem-identification', methods=['GET'])
def generate_question():
    """
    Endpoint to generate a new "Search problem identification" question.
    Accepts a 'lang' query parameter ('en' or 'ro'). Defaults to 'en'.
    """
    lang = request.args.get('lang', 'en')
    if lang not in ['en', 'ro']:
        return jsonify({"error": "Unsupported language. Use 'en' or 'ro'."}), 400

    question_data = question_service.generate_search_problem_question(
        language_code=lang)
    if "error" in question_data:
        return jsonify(question_data), 404
    return jsonify(question_data)


@api_blueprint.route('/questions/solve/search-problem-identification', methods=['POST'])
def solve_question():
    """
    Endpoint to evaluate a user's answer with dynamic scoring.
    Expects 'problem_key', 'user_answer_key', and 'user_explanation'.
    """
    data = request.get_json()
    # NEW: Check for 'user_explanation'
    if not data or 'problem_key' not in data or 'user_answer_key' not in data or 'user_explanation' not in data:
        return jsonify({"error": "Missing 'problem_key', 'user_answer_key', or 'user_explanation' in request body"}), 400

    problem_key = data['problem_key']
    user_answer_key = data['user_answer_key']
    user_explanation = data['user_explanation']

    lang = data.get('lang', 'en')
    if lang not in ['en', 'ro']:
        lang = 'en'

    # UPDATED: Call the refactored solve function
    result = question_service.solve_search_problem_question_dynamically(
        problem_key=problem_key,
        user_answer_key=user_answer_key,
        user_explanation=user_explanation,
        language_code=lang
    )

    if "error" in result:
        return jsonify(result), 404

    return jsonify(result)


@api_blueprint.route('/questions/generate/game-theory', methods=['GET'])
def generate_game_theory_question():
    """Generate a new game theory question (minimax / alpha-beta)."""
    lang = request.args.get('lang', 'en')
    if lang not in ['en', 'ro']:
        return jsonify({"error": "Unsupported language. Use 'en' or 'ro'."}), 400

    question_data = game_theory_service.generate_game_theory_question(
        language_code=lang)
    if "error" in question_data:
        return jsonify(question_data), 404
    return jsonify(question_data)


@api_blueprint.route('/questions/solve/game-theory', methods=['POST'])
def solve_game_theory_question():
    """Evaluate a user's answer for a game theory question."""
    data = request.get_json()
    if not data or 'problem_key' not in data or 'user_answer_key' not in data or 'user_explanation' not in data:
        return jsonify({"error": "Missing 'problem_key', 'user_answer_key', or 'user_explanation' in request body"}), 400

    problem_key = data['problem_key']
    user_answer_key = data['user_answer_key']
    user_explanation = data['user_explanation']
    lang = data.get('lang', 'en')

    if lang not in ['en', 'ro']:
        lang = 'en'

    result = game_theory_service.solve_game_theory_question_dynamically(
        problem_key=problem_key,
        user_answer_key=user_answer_key,
        user_explanation=user_explanation,
        language_code=lang
    )

    if "error" in result:
        return jsonify(result), 404

    return jsonify(result)


# --- Exam Questions Endpoints ---

@api_blueprint.route('/questions', methods=['GET'])
@api_blueprint.route('/exam-questions', methods=['GET'])
def get_exam_questions():
    """
    Endpoint to retrieve exam questions with optional filters.

    Query Parameters:
        - topic (str): Filter by topic (default: "minimax")
        - subtopic (str): Filter by subtopic (optional)
        - difficulty (str): Filter by difficulty (easy, medium, hard)
        - question_type (str): Filter by question type (mcq, open-ended, coding)
        - limit (int): Maximum number of questions to return

    Returns:
        JSON array of question objects (without correct answers)
    """
    # Get query parameters
    topic = request.args.get('topic', 'minimax')
    subtopic = request.args.get('subtopic', None)
    difficulty = request.args.get('difficulty', None)
    question_type = request.args.get('question_type', None)
    limit_str = request.args.get('limit', None)

    # Validate limit parameter
    limit = None
    if limit_str:
        try:
            limit = int(limit_str)
            if limit <= 0:
                return jsonify({"error": "Limit must be a positive integer"}), 400
        except ValueError:
            return jsonify({"error": "Limit must be a valid integer"}), 400

    # Validate filters
    is_valid, error_message = exam_question_service.validate_question_filters(
        difficulty=difficulty,
        question_type=question_type
    )
    if not is_valid:
        return jsonify({"error": error_message}), 400

    # Retrieve questions
    questions = exam_question_service.get_questions(
        topic=topic,
        subtopic=subtopic,
        difficulty=difficulty,
        question_type=question_type,
        limit=limit
    )

    # Convert to dict without answers
    questions_data = [q.to_dict(include_answer=False) for q in questions]

    return jsonify({
        "count": len(questions_data),
        "questions": questions_data
    })


@api_blueprint.route('/exam-questions/<int:question_id>', methods=['GET'])
def get_exam_question_by_id(question_id):
    """
    Endpoint to retrieve a single exam question by ID.

    Path Parameters:
        - question_id (int): The question ID

    Returns:
        JSON object with question details (without correct answer)
    """
    question = exam_question_service.get_question_by_id(question_id)

    if not question:
        return jsonify({"error": "Question not found"}), 404

    return jsonify(question.to_dict(include_answer=False))


@api_blueprint.route('/exam-questions/<int:question_id>/answer', methods=['GET'])
def get_exam_question_answer(question_id):
    """
    Protected endpoint to retrieve the correct answer for a question.

    Path Parameters:
        - question_id (int): The question ID

    Returns:
        JSON object with question details including correct answer

    Note: In a production environment, this endpoint should be protected
    with authentication/authorization middleware.
    """
    # TODO: Add authentication/authorization check here
    # For now, this is a simple endpoint without auth

    question = exam_question_service.get_question_by_id(question_id)

    if not question:
        return jsonify({"error": "Question not found"}), 404

    return jsonify(question.to_dict(include_answer=True))


# --- NEW: Varied Questions Endpoints (1500+ variations) ---

@api_blueprint.route('/questions/generate/varied-search', methods=['GET'])
def generate_varied_search():
    """
    Generate a varied search problem question (500+ variations).
    Each call produces a different variation!
    """
    lang = request.args.get('lang', 'en')
    question_data = varied_questions_service.generate_diverse_search_question(
        language_code=lang)
    return jsonify(question_data)


@api_blueprint.route('/questions/generate/varied-game-theory', methods=['GET'])
def generate_varied_game_theory():
    """
    Generate a varied game theory question (500+ variations).
    Each call produces a different variation!
    """
    lang = request.args.get('lang', 'en')
    question_data = varied_questions_service.generate_diverse_game_theory_question(
        language_code=lang)
    return jsonify(question_data)


@api_blueprint.route('/questions/generate/varied-csp', methods=['GET'])
def generate_varied_csp():
    """
    Generate a varied CSP question (500+ variations).
    Each call produces a different variation!
    """
    lang = request.args.get('lang', 'en')
    question_data = varied_questions_service.generate_diverse_csp_question(
        language_code=lang)
    return jsonify(question_data)


@api_blueprint.route('/questions/generate/varied', methods=['GET'])
def generate_varied_any():
    """
    Generate a random varied question from any category (1500 total variations).
    Query params:
        - category (optional): 'search', 'game_theory', or 'csp'
        - lang (optional): 'en' or 'ro' (default: 'en')
    """
    category = request.args.get('category', None)
    lang = request.args.get('lang', 'en')

    question_data = varied_questions_service.generate_varied_question(
        category=category, language_code=lang)
    return jsonify(question_data)


# ============ AI QUESTION ANSWERING ENDPOINTS ============

@api_blueprint.route('/ai/validate-question', methods=['POST'])
def validate_ai_question():
    """
    Validates if a user question is related to AI topics (Game Theory, Search, CSP).
    Returns validation status and confidence score.
    """
    data = request.get_json()

    if not data or 'question' not in data:
        return jsonify({"error": "Missing 'question' in request body"}), 400

    question = data.get('question', '').strip()

    try:
        validator = QuestionValidator()
        is_valid, confidence, reason = validator.validate_question(question)

        return jsonify({
            'is_valid': is_valid,
            'confidence': round(confidence, 3),
            'confidence_level': validator.get_confidence_level(confidence),
            'reason': reason,
            'status': 'success'
        }), 200

    except Exception as e:
        return jsonify({
            'error': f'Validation error: {str(e)}',
            'status': 'error'
        }), 500


# ============ Minimax / Alpha-Beta evaluation ============

@api_blueprint.route('/game-theory/minimax-eval', methods=['POST'])
def minimax_eval():
    """Evaluate a minimax/alpha-beta tree provided as text.

    Body:
    {
      "tree": "A: MAX children=B,C\nB: MIN children=D,E\n..."
    }
    Returns root_value, visited_leaves, and a trace of alpha/beta updates.
    """
    data = request.get_json()
    if not data or 'tree' not in data:
        return jsonify({"error": "Missing 'tree' in body"}), 400

    tree_text = data['tree']
    try:
        result = game_theory_service.evaluate_minimax_tree(tree_text)
        return jsonify({"status": "success", **result})
    except Exception as e:
        return jsonify({"error": str(e)}), 400


@api_blueprint.route('/questions/generate/minimax-alpha-beta', methods=['GET'])
def generate_minimax_alpha_beta_question():
    """Generate a Minimax/Alpha-Beta tree question with tree text and expected answer."""
    lang = request.args.get('lang', 'en')
    question_data = game_theory_service.generate_minimax_tree_question(
        language_code=lang)
    return jsonify(question_data)


@api_blueprint.route('/ai/answer', methods=['POST'])
def get_ai_answer():
    """
    Gets AI answer to a validated question.
    First validates the question, then generates answer using AI.

    If the question contains computational input (e.g., game matrix, tree),
    it will compute the actual answer. Otherwise, it provides educational explanations.

    Request body:
    {
        "question": "What is minimax algorithm?",
        "answer_type": "detailed" or "brief",
        "lang": "en" or "ro" (optional, default: "en")
    }
    """
    data = request.get_json()

    if not data or 'question' not in data:
        return jsonify({"error": "Missing 'question' in request body"}), 400

    question = data.get('question', '').strip()
    answer_type = data.get('answer_type', 'detailed')
    lang = data.get('lang', 'en')

    if answer_type not in ['brief', 'detailed']:
        answer_type = 'detailed'

    if lang not in ['en', 'ro']:
        lang = 'en'

    try:
        # Step 1: Validate question
        validator = QuestionValidator()
        is_valid, confidence, reason = validator.validate_question(question)

        if not is_valid:
            return jsonify({
                'error': reason,
                'status': 'invalid_question',
                'confidence': round(confidence, 3)
            }), 400

        # Step 2: Try to compute actual answer if question has variable input
        computed = ai_calculator.answer_question(question, lang)

        if computed['success']:
            # Question had computable input - return calculated answer
            return jsonify({
                'question': question,
                'answer': computed['answer'],
                'answer_type': computed['answer_type'],
                'computed_data': computed.get('data', {}),
                'confidence': round(confidence, 3),
                'confidence_level': validator.get_confidence_level(confidence),
                'status': 'computed',
                'is_computational': True
            }), 200

        # Step 3: If no computable input, generate educational answer
        generator = AIAnswerGenerator()
        answer = generator.generate_answer(question, answer_type)

        return jsonify({
            'question': question,
            'answer': answer,
            'confidence': round(confidence, 3),
            'confidence_level': validator.get_confidence_level(confidence),
            'answer_type': answer_type,
            'status': 'success',
            'is_computational': False
        }), 200

    except Exception as e:
        return jsonify({
            'error': f'Error generating answer: {str(e)}',
            'status': 'error'
        }), 500


@api_blueprint.route('/ai/compute', methods=['POST'])
def compute_ai_answer():
    """
    Computes actual answers using backend algorithms.
    Specifically for questions with variable input (game matrices, trees, etc.)

    Request body:
    {
        "question": "For the given game in normal form...",
        "lang": "en" or "ro" (optional, default: "en")
    }

    Returns:
    {
        "success": true/false,
        "answer": "Human-readable explanation",
        "data": { detailed computation results },
        "answer_type": "nash_equilibrium|minimax|csp|search"
    }
    """
    data = request.get_json()

    if not data or 'question' not in data:
        return jsonify({"error": "Missing 'question' in request body"}), 400

    question = data.get('question', '').strip()
    lang = data.get('lang', 'en')

    if lang not in ['en', 'ro']:
        lang = 'en'

    try:
        result = ai_calculator.answer_question(question, lang)

        if result['success']:
            return jsonify(result), 200
        else:
            return jsonify(result), 400

    except Exception as e:
        error_msg = f"Error computing answer: {str(e)}"
        if lang == 'ro':
            error_msg = f"Eroare la calcularea răspunsului: {str(e)}"

        return jsonify({
            'success': False,
            'error': error_msg
        }), 500


# ============ Nash Equilibrium Endpoints ============

@api_blueprint.route('/questions/generate/nash-equilibrium', methods=['GET'])
def generate_nash_question():
    """Generate a Nash Equilibrium question with random game matrix."""
    lang = request.args.get('lang', 'en')
    question_data = nash_equilibrium_service.generate_nash_equilibrium_question(
        language_code=lang)
    return jsonify(question_data)


@api_blueprint.route('/game-theory/nash-eval', methods=['POST'])
def nash_eval():
    """Evaluate a Nash equilibrium answer.

    Body:
    {
      "game_matrix": [[{"p1": val, "p2": val}, ...], ...],
      "rows": ["A", "B"],
      "cols": ["X", "Y"],
      "user_answer_key": "has_eq" or "no_eq",
      "user_explanation": "...",
      "problem_key": "nash_eq_..." (optional),
      "lang": "en" or "ro" (optional)
    }
    """
    data = request.get_json()
    if not data or 'game_matrix' not in data or 'rows' not in data or 'cols' not in data or 'user_answer_key' not in data:
        return jsonify({"error": "Missing required fields in body"}), 400

    game_matrix = data['game_matrix']
    rows = data['rows']
    cols = data['cols']
    user_answer_key = data['user_answer_key']
    user_explanation = data.get('user_explanation', '')
    problem_key = data.get('problem_key', 'nash_eq_default')
    lang = data.get('lang', 'en')

    try:
        result = nash_equilibrium_service.evaluate_nash_answer(
            game_matrix, rows, cols, user_answer_key, user_explanation, problem_key, lang)
        return jsonify({"status": "success", **result})
    except Exception as e:
        return jsonify({"error": str(e)}), 400


# ============ CSP Backtracking Endpoints ============

@api_blueprint.route('/questions/generate/csp-backtracking', methods=['GET'])
def generate_csp_backtracking_question():
    """Generate a CSP Backtracking question with FC, MRV, or AC-3 optimization.

    Query parameters:
        - lang: 'en' or 'ro' (default: 'en')
        - optimization: 'FC', 'MRV', or 'AC3' (default: random)
    """
    lang = request.args.get('lang', 'en')
    optimization = request.args.get('optimization', None)

    if lang not in ['en', 'ro']:
        lang = 'en'

    if optimization and optimization not in ['FC', 'MRV', 'AC3']:
        return jsonify({"error": "Invalid optimization. Use 'FC', 'MRV', or 'AC3'"}), 400

    try:
        question_data = csp_backtracking_service.generate_csp_backtracking_question(
            language_code=lang,
            optimization=optimization
        )
        return jsonify(question_data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500


@api_blueprint.route('/csp/backtracking-eval', methods=['POST'])
def csp_backtracking_eval():
    """Evaluate a CSP Backtracking answer.

    Body:
    {
      "problem_data": {...},        # Original problem structure
      "algorithm_result": {...},    # Result from solve_csp_with_optimization
      "user_answer": "X2=3, X3=1",  # User's assignment string
      "user_explanation": "...",     # User's explanation
      "problem_key": "csp_bt_...",
      "lang": "en" or "ro" (optional)
    }
    """
    data = request.get_json()
    if not data or 'problem_data' not in data or 'algorithm_result' not in data or 'user_answer' not in data:
        return jsonify({"error": "Missing required fields in body"}), 400

    problem_data = data['problem_data']
    algorithm_result = data['algorithm_result']
    user_answer = data['user_answer']
    user_explanation = data.get('user_explanation', '')
    problem_key = data.get('problem_key', 'csp_bt_default')
    lang = data.get('lang', 'en')

    try:
        result = csp_backtracking_service.evaluate_csp_answer(
            problem_data, algorithm_result, user_answer,
            user_explanation, problem_key, lang
        )
        return jsonify({"status": "success", **result})
    except Exception as e:
        return jsonify({"error": str(e)}), 400


# ============ PDF Generation and Upload Endpoints ============

@api_blueprint.route('/questions/download-pdf', methods=['POST'])
def download_question_pdf():
    """
    Generate and download a PDF for a specific question.

    Body:
    {
      "question_data": {...},  # Full question data
      "lang": "en" or "ro"
    }
    """
    data = request.get_json()

    if not data or 'question_data' not in data:
        return jsonify({"error": "Missing 'question_data' in request body"}), 400

    question_data = data['question_data']
    lang = data.get('lang', 'en')

    if lang not in ['en', 'ro']:
        lang = 'en'

    try:
        pdf_buffer = generate_question_pdf(question_data, lang)

        # Generate filename
        problem_key = question_data.get('problem_key', 'question')
        filename = f"smartest_question_{problem_key}.pdf"

        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=filename
        )

    except Exception as e:
        return jsonify({"error": f"Failed to generate PDF: {str(e)}"}), 500


@api_blueprint.route('/evaluations/download-pdf', methods=['POST'])
def download_evaluation_pdf():
    """
    Generate and download a PDF for an evaluation result.

    Body:
    {
      "question_data": {...},    # Original question
      "user_answer": {...},      # User's submitted answer
      "evaluation": {...},       # Evaluation results
      "lang": "en" or "ro"
    }
    """
    data = request.get_json()

    if not data or 'question_data' not in data or 'user_answer' not in data or 'evaluation' not in data:
        return jsonify({"error": "Missing required fields in request body"}), 400

    question_data = data['question_data']
    user_answer = data['user_answer']
    evaluation = data['evaluation']
    lang = data.get('lang', 'en')

    if lang not in ['en', 'ro']:
        lang = 'en'

    try:
        pdf_buffer = generate_evaluation_pdf(
            question_data, user_answer, evaluation, lang)

        # Generate filename
        problem_key = question_data.get('problem_key', 'evaluation')
        filename = f"smartest_evaluation_{problem_key}.pdf"

        return send_file(
            pdf_buffer,
            mimetype='application/pdf',
            as_attachment=True,
            download_name=filename
        )

    except Exception as e:
        return jsonify({"error": f"Failed to generate evaluation PDF: {str(e)}"}), 500


@api_blueprint.route('/answers/upload-pdf', methods=['POST'])
def upload_answer_pdf():
    """
    Upload a PDF containing an answer and parse it.

    Form data:
      - file: PDF file upload
      - question_type: 'nash', 'minimax', 'csp', 'search', or 'general'

    Returns:
      Parsed answer data that can be used for evaluation.
    """
    # Check if file is present
    if 'file' not in request.files:
        return jsonify({"error": "No file uploaded"}), 400

    file = request.files['file']
    question_type = request.form.get('question_type', 'general')

    # Validate PDF
    is_valid, error_message = validate_pdf_upload(file)
    if not is_valid:
        return jsonify({"error": error_message}), 400

    try:
        # Extract text from PDF
        text = extract_text_from_pdf(file)

        # Parse answer from text
        parsed_data = parse_answer_from_text(text, question_type)

        if not parsed_data.get('answer'):
            return jsonify({
                "error": "Could not extract answer from PDF. Please ensure the PDF contains a clear answer section.",
                "extracted_text": text[:500]  # First 500 chars for debugging
            }), 400

        return jsonify({
            "status": "success",
            "parsed_answer": parsed_data['answer'],
            "parsed_explanation": parsed_data.get('explanation'),
            "full_text": text,
            "message": "Answer successfully extracted from PDF"
        }), 200

    except Exception as e:
        return jsonify({"error": f"Failed to process PDF: {str(e)}"}), 500


# ============ COMPREHENSIVE TEST GENERATOR ============

@api_blueprint.route('/test/chapters', methods=['GET'])
def get_chapters():
    """Get available chapters for test generation."""
    lang = request.args.get('lang', 'ro')
    chapters = comprehensive_test_service.get_available_chapters(lang)
    return jsonify({'chapters': chapters})


@api_blueprint.route('/test/generate', methods=['POST'])
def generate_comprehensive_test():
    """
    Generate a comprehensive test with chapter selection.

    Body:
    {
      "chapters": ["curs2_strategii_neinformate", "curs4_csp", "curs5_teoria_jocurilor"],
      "num_questions": 10,
      "lang": "ro" or "en"
    }
    """
    data = request.get_json()

    if not data or 'chapters' not in data or 'num_questions' not in data:
        return jsonify({"error": "Missing 'chapters' or 'num_questions'"}), 400

    chapters = data['chapters']
    num_questions = data['num_questions']
    lang = data.get('lang', 'ro')

    if not isinstance(chapters, list) or len(chapters) == 0:
        return jsonify({"error": "Chapters must be a non-empty list"}), 400

    if not isinstance(num_questions, int) or num_questions <= 0 or num_questions > 50:
        return jsonify({"error": "num_questions must be between 1 and 50"}), 400

    try:
        test_data = comprehensive_test_service.generate_comprehensive_test(
            chapters, num_questions, lang
        )
        return jsonify(test_data)
    except Exception as e:
        return jsonify({"error": f"Failed to generate test: {str(e)}"}), 500
