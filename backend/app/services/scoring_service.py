from nltk.corpus import stopwords
from nltk.tokenize import word_tokenize
from app.models import db, ProblemKeyword # Import the new model

# --- CONFIGURATION ---
# Disabled SentenceTransformer due to torch meta tensor issues
# Using simple similarity metrics instead
_USE_SEMANTIC = False

def _calculate_text_similarity(text1, text2):
    """
    Simple text similarity using word overlap.
    Returns a score between 0 and 1.
    """
    try:
        # Tokenize and lowercase
        words1 = set(word_tokenize(text1.lower()))
        words2 = set(word_tokenize(text2.lower()))
        
        # Remove stopwords
        stop_words = set(stopwords.words('english'))
        words1 = words1 - stop_words
        words2 = words2 - stop_words
        
        # Calculate Jaccard similarity
        if not words1 and not words2:
            return 1.0
        if not words1 or not words2:
            return 0.0
        
        intersection = len(words1 & words2)
        union = len(words1 | words2)
        similarity = intersection / union if union > 0 else 0.0
        return similarity
    except Exception as e:
        print(f"Similarity calculation error: {e}")
        return 0.0

def _count_keyword_matches(text, problem_key, lang='en'):
    """
    Counts how many predefined keywords appear in the text by querying the database.
    """
    # 1. Fetch keywords for the given problem and language from the database
    keyword_objects = db.session.query(ProblemKeyword).filter(
        ProblemKeyword.problem_type.has(key=problem_key),
        ProblemKeyword.language_code == lang
    ).all()
    
    if not keyword_objects:
        return 0

    keywords = {k.keyword.lower() for k in keyword_objects}
    
    # 2. Get the appropriate stopwords for the language
    stop_words = []
    if lang == 'en':
        stop_words = set(stopwords.words('english'))
    elif lang == 'ro':
        stop_words = set(stopwords.words('romanian'))
    
    # 3. Tokenize and count matches
    text_lower = text.lower()
    tokens = word_tokenize(text_lower)
    filtered_tokens = {word for word in tokens if word.isalpha() and word not in stop_words}
    
    matches = len(keywords.intersection(filtered_tokens))
    return matches


# --- MAIN SCORING LOGIC ---

def calculate_dynamic_score(is_correct_choice, user_explanation, golden_explanation, problem_key, lang='en'):
    """
    Calculates a nuanced score based on correctness, similarity, and keyword usage.
    """
    score_breakdown = {}
    total_score = 0

    # 1. Correctness Score (Max 60 points)
    correctness_score = 60 if is_correct_choice else 0
    score_breakdown['correctness_score'] = f"{correctness_score}/60"
    total_score += correctness_score

    # 2. Argument Similarity Score (Max 30 points)
    similarity = _calculate_text_similarity(user_explanation, golden_explanation)
    argument_score = round(30 * (max(0, similarity) ** 1.5))
    score_breakdown['argument_similarity_score'] = f"{argument_score}/30 (Similarity: {similarity:.2%})"
    total_score += argument_score

    # 3. Keyword Usage Score (Max 10 points)
    keyword_matches = _count_keyword_matches(user_explanation, problem_key, lang)
    keyword_score = min(keyword_matches * 2, 10)
    
    keyword_details = f"({keyword_matches} keywords found)"
    score_breakdown['keyword_usage_score'] = f"{keyword_score}/10 {keyword_details}"
    total_score += keyword_score

    # Final score capped between 0 and 100
    final_score = max(0, min(total_score, 100))
    
    return round(final_score), score_breakdown