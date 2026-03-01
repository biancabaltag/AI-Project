"""Service for parsing PDF documents uploaded by users containing answers."""

import re
from PyPDF2 import PdfReader
from io import BytesIO


def extract_text_from_pdf(pdf_file):
    """
    Extract text from a PDF file.

    Args:
        pdf_file: file-like object or bytes representing a PDF

    Returns:
        str: extracted text from all pages
    """
    try:
        # Handle both file objects and bytes
        if isinstance(pdf_file, bytes):
            pdf_file = BytesIO(pdf_file)

        reader = PdfReader(pdf_file)
        text = ""

        for page in reader.pages:
            text += page.extract_text() + "\n"

        return text.strip()

    except Exception as e:
        raise ValueError(f"Failed to extract text from PDF: {str(e)}")


def parse_answer_from_text(text, question_type='general'):
    """
    Parse answer from extracted PDF text based on question type.
    Uses regex patterns to find answers in various formats.

    Args:
        text: extracted text from PDF
        question_type: type of question ('nash', 'minimax', 'csp', 'search', 'general')

    Returns:
        dict: parsed answer with 'answer' and optional 'explanation' fields
    """
    result = {
        'answer': None,
        'explanation': None
    }

    # Clean text
    text = text.strip()

    # Look for answer section
    answer_patterns = [
        r'Răspuns\s*:?\s*(.+?)(?=Explicație|Justificare|$)',
        r'Answer\s*:?\s*(.+?)(?=Explanation|Justification|$)',
        r'Your Answer\s*:?\s*(.+?)(?=Explanation|Justification|$)',
        r'Răspunsul dumneavoastră\s*:?\s*(.+?)(?=Explicație|Justificare|$)',
    ]

    for pattern in answer_patterns:
        match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
        if match:
            result['answer'] = match.group(1).strip()
            break

    # If no section found, try to extract based on question type
    if not result['answer']:
        result['answer'] = _extract_answer_by_type(text, question_type)

    # Look for explanation/justification section
    explanation_patterns = [
        r'(?:Explicație|Justificare)\s*:?\s*(.+?)$',
        r'(?:Explanation|Justification)\s*:?\s*(.+?)$',
    ]

    for pattern in explanation_patterns:
        match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
        if match:
            result['explanation'] = match.group(1).strip()
            break

    # If still no answer found, use entire text as answer
    if not result['answer']:
        # Remove common headers/footers
        cleaned_text = re.sub(r'SmarTest AI.*?(?:\n|$)',
                              '', text, flags=re.IGNORECASE)
        cleaned_text = re.sub(
            r'(?:Generat automat|Auto-generated).*?(?:\n|$)', '', cleaned_text, flags=re.IGNORECASE)
        cleaned_text = re.sub(r'ID\s*:.*?(?:\n|$)', '',
                              cleaned_text, flags=re.IGNORECASE)
        cleaned_text = re.sub(r'(?:Dată|Date)\s*:.*?(?:\n|$)',
                              '', cleaned_text, flags=re.IGNORECASE)
        # Remove answer lines
        cleaned_text = re.sub(r'_{5,}', '', cleaned_text)

        result['answer'] = cleaned_text.strip()

    return result


def _extract_answer_by_type(text, question_type):
    """
    Extract answer based on specific question type patterns.

    Args:
        text: cleaned text
        question_type: type of question

    Returns:
        str: extracted answer or None
    """
    if question_type == 'nash':
        # Look for Nash equilibrium patterns: (strategy1, strategy2) or similar
        patterns = [
            r'\(([^,]+),\s*([^)]+)\)',
            r'Echilibrul Nash[:\s]+(.+?)(?:\n|$)',
            r'Nash Equilibrium[:\s]+(.+?)(?:\n|$)',
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(0).strip()

    elif question_type == 'minimax':
        # Look for numeric values or node identifiers
        patterns = [
            r'Valoarea finală[:\s]+(-?\d+)',
            r'Final value[:\s]+(-?\d+)',
            r'Răspuns[:\s]+(-?\d+)',
            r'Answer[:\s]+(-?\d+)',
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(1).strip()

    elif question_type == 'csp':
        # Look for CSP solutions: variable assignments
        patterns = [
            r'Soluția[:\s]+(.+?)(?:\n\n|$)',
            r'Solution[:\s]+(.+?)(?:\n\n|$)',
            r'\{[^}]+\}',  # Match dict-like structures
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE | re.DOTALL)
            if match:
                return match.group(0).strip()

    elif question_type == 'search':
        # Look for strategy names or problem identifiers
        patterns = [
            r'Strateg(?:ia|y)[:\s]+(.+?)(?:\n|$)',
            r'Algorithm[:\s]+(.+?)(?:\n|$)',
            r'(?:A\*|BFS|DFS|Greedy|Uniform Cost)',
        ]
        for pattern in patterns:
            match = re.search(pattern, text, re.IGNORECASE)
            if match:
                return match.group(0).strip()

    # Default: try to find any substantial text block
    lines = [line.strip() for line in text.split('\n') if line.strip()]
    if lines:
        # Return first substantial line (more than 5 chars)
        for line in lines:
            if len(line) > 5 and not any(keyword in line.lower() for keyword in ['smartest', 'generat', 'auto-generated', 'date', 'dată']):
                return line

    return None


def validate_pdf_upload(file):
    """
    Validate that uploaded file is a valid PDF.

    Args:
        file: uploaded file object (Flask FileStorage)

    Returns:
        tuple: (is_valid: bool, error_message: str or None)
    """
    # Check if file exists
    if not file:
        return False, "No file uploaded"

    # Check filename
    if file.filename == '':
        return False, "No file selected"

    # Check extension
    if not file.filename.lower().endswith('.pdf'):
        return False, "File must be a PDF document"

    # Check file size (max 10MB)
    file.seek(0, 2)  # Seek to end
    size = file.tell()
    file.seek(0)  # Reset to beginning

    if size > 10 * 1024 * 1024:  # 10MB
        return False, "File size must be less than 10MB"

    # Try to read as PDF
    try:
        reader = PdfReader(file)
        if len(reader.pages) == 0:
            return False, "PDF has no pages"
        file.seek(0)  # Reset for further processing
        return True, None
    except Exception as e:
        return False, f"Invalid PDF file: {str(e)}"
