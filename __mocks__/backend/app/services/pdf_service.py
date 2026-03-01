# -*- coding: utf-8 -*-
"""
Professional PDF Service for AI Question Platform
Generates beautiful, readable PDFs with full Romanian diacritics support
"""

from io import BytesIO
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import cm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, KeepTogether
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
import os


def register_fonts():
    """Register fonts that support Romanian diacritics"""
    try:
        font_dir = "C:/Windows/Fonts/"

        # Register Arial - Windows standard font with full Romanian support
        if os.path.exists(font_dir + "arial.ttf"):
            pdfmetrics.registerFont(TTFont('Arial', font_dir + 'arial.ttf'))
            pdfmetrics.registerFont(
                TTFont('Arial-Bold', font_dir + 'arialbd.ttf'))
            print("✓ Arial fonts registered successfully for Romanian diacritics")
            return 'Arial'

        # Fallback to Calibri
        if os.path.exists(font_dir + "calibri.ttf"):
            pdfmetrics.registerFont(
                TTFont('Calibri', font_dir + 'calibri.ttf'))
            pdfmetrics.registerFont(
                TTFont('Calibri-Bold', font_dir + 'calibrib.ttf'))
            print("✓ Calibri fonts registered successfully")
            return 'Calibri'

    except Exception as e:
        print(f"✗ Font registration error: {e}")

    # Use Helvetica as fallback (NO diacritics support)
    print("⚠ Warning: Using Helvetica - Romanian diacritics will NOT display correctly!")
    return 'Helvetica'


# Register fonts at module load
FONT_FAMILY = register_fonts()
FONT_NORMAL = FONT_FAMILY
FONT_BOLD = f"{FONT_FAMILY}-Bold" if FONT_FAMILY != 'Helvetica' else 'Helvetica-Bold'


def create_custom_styles():
    """Create professional paragraph styles with Romanian support"""
    styles = getSampleStyleSheet()

    # Main Title Style - Large, bold, professional blue
    styles.add(ParagraphStyle(
        name='MainTitle',
        parent=styles['Heading1'],
        fontName=FONT_BOLD,
        fontSize=26,
        leading=32,
        textColor=colors.HexColor('#1a5490'),
        alignment=TA_CENTER,
        spaceAfter=20,
        spaceBefore=10
    ))

    # Section Title - Bold, dark blue
    styles.add(ParagraphStyle(
        name='SectionTitle',
        parent=styles['Heading2'],
        fontName=FONT_BOLD,
        fontSize=14,
        leading=18,
        textColor=colors.HexColor('#2c3e50'),
        spaceAfter=12,
        spaceBefore=16,
        leftIndent=0
    ))

    # Question Text - Clear, readable black text
    styles.add(ParagraphStyle(
        name='QuestionText',
        parent=styles['BodyText'],
        fontName=FONT_NORMAL,
        fontSize=11,
        leading=16,
        textColor=colors.black,
        alignment=TA_JUSTIFY,
        spaceAfter=12,
        leftIndent=0,
        rightIndent=0
    ))

    # Code Style - Monospace with light background
    styles.add(ParagraphStyle(
        name='CodeBlock',
        parent=styles['Code'],
        fontName='Courier-Bold',
        fontSize=10,
        leading=14,
        textColor=colors.HexColor('#2c3e50'),
        backColor=colors.HexColor('#f7f9fc'),
        leftIndent=20,
        rightIndent=20,
        spaceBefore=10,
        spaceAfter=10,
        borderPadding=8
    ))

    # Answer Style
    styles.add(ParagraphStyle(
        name='Answer',
        parent=styles['BodyText'],
        fontName=FONT_NORMAL,
        fontSize=11,
        leading=16,
        textColor=colors.HexColor('#27ae60'),
        spaceAfter=10
    ))

    # Score Style
    styles.add(ParagraphStyle(
        name='Score',
        parent=styles['BodyText'],
        fontName=FONT_BOLD,
        fontSize=13,
        leading=16,
        textColor=colors.HexColor('#27ae60'),
        spaceAfter=10
    ))

    # Footer Style
    styles.add(ParagraphStyle(
        name='Footer',
        parent=styles['Normal'],
        fontName=FONT_NORMAL,
        fontSize=9,
        leading=12,
        textColor=colors.HexColor('#7f8c8d'),
        alignment=TA_CENTER
    ))

    return styles


def clean_text(text):
    """Clean and ensure proper encoding for Romanian text"""
    if not text:
        return ""

    text = str(text)

    # Ensure proper Romanian diacritics
    replacements = {
        'Ã¢': 'â', 'Ã®': 'î', 'Ã¡': 'á', 'Ã ': 'à',
        'Å£': 'ț', 'Å¢': 'Ț', 'Å¡': 'ș', 'Å ': 'Ș',
        'ţ': 'ț', 'Ţ': 'Ț', 'ş': 'ș', 'Ş': 'Ș'
    }

    for old, new in replacements.items():
        text = text.replace(old, new)

    # Clean HTML entities
    text = text.replace('&nbsp;', ' ').replace('&amp;', '&')
    text = text.replace('&lt;', '<').replace('&gt;', '>')
    text = text.replace('&quot;', '"').replace('&#39;', "'")

    return text


def create_decorative_line():
    """Create a professional decorative line separator"""
    line_table = Table([['']], colWidths=[17*cm])
    line_table.setStyle(TableStyle([
        ('LINEABOVE', (0, 0), (-1, 0), 2, colors.HexColor('#1a5490')),
        ('TOPPADDING', (0, 0), (-1, -1), 0),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
    ]))
    return line_table


def create_answer_box(height_cm=8):
    """Create a large, professional answer box"""
    answer_box = Table(
        [['']],
        colWidths=[17*cm],
        rowHeights=[height_cm*cm]
    )
    answer_box.setStyle(TableStyle([
        ('BOX', (0, 0), (-1, -1), 2, colors.HexColor('#1a5490')),
        ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f8fafe')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 15),
        ('RIGHTPADDING', (0, 0), (-1, -1), 15),
        ('TOPPADDING', (0, 0), (-1, -1), 15),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 15),
    ]))
    return answer_box


def format_nash_table(data, styles):
    """Format Nash equilibrium payoff matrix beautifully"""
    if not data or not isinstance(data, dict):
        return None

    # Extract matrix data
    matrix = data.get('payoffMatrix', data.get('matrix', []))
    row_player = data.get('rowPlayer', 'Jucător 1')
    col_player = data.get('colPlayer', 'Jucător 2')
    row_strategies = data.get('rowStrategies', [])
    col_strategies = data.get('colStrategies', [])

    if not matrix:
        return None

    # Build table with headers
    table_data = [['']]
    for col_strat in col_strategies:
        table_data[0].append(
            Paragraph(f"<b>{clean_text(col_strat)}</b>", styles['QuestionText']))

    for i, row_strat in enumerate(row_strategies):
        row = [Paragraph(f"<b>{clean_text(row_strat)}</b>",
                         styles['QuestionText'])]
        for j in range(len(col_strategies)):
            if i < len(matrix) and j < len(matrix[i]):
                cell_value = matrix[i][j]
                if isinstance(cell_value, (list, tuple)) and len(cell_value) == 2:
                    cell_text = f"<b>({cell_value[0]}, {cell_value[1]})</b>"
                else:
                    cell_text = f"<b>{cell_value}</b>"
                row.append(Paragraph(cell_text, styles['QuestionText']))
            else:
                row.append('')
        table_data.append(row)

    # Calculate column widths
    num_cols = len(table_data[0])
    col_width = 14*cm / (num_cols - 1) if num_cols > 1 else 3*cm
    col_widths = [3*cm] + [col_width] * (num_cols - 1)

    # Create beautiful table
    table = Table(table_data, colWidths=col_widths)
    table.setStyle(TableStyle([
        # Header styling
        ('BACKGROUND', (1, 0), (-1, 0), colors.HexColor('#1a5490')),
        ('TEXTCOLOR', (1, 0), (-1, 0), colors.white),
        ('BACKGROUND', (0, 1), (0, -1), colors.HexColor('#1a5490')),
        ('TEXTCOLOR', (0, 1), (0, -1), colors.white),

        # Cell styling - WHITE background with BLACK text for payoffs
        ('BACKGROUND', (1, 1), (-1, -1), colors.white),
        ('TEXTCOLOR', (1, 1), (-1, -1), colors.black),

        # Borders - thick dark blue
        ('GRID', (0, 0), (-1, -1), 2, colors.HexColor('#1a5490')),
        ('BOX', (0, 0), (-1, -1), 3, colors.HexColor('#1a5490')),

        # Alignment and padding
        ('ALIGN', (0, 0), (-1, -1), 'CENTER'),
        ('VALIGN', (0, 0), (-1, -1), 'MIDDLE'),
        ('FONTNAME', (0, 0), (-1, -1), FONT_BOLD),
        ('FONTSIZE', (0, 0), (-1, -1), 11),
        ('LEFTPADDING', (0, 0), (-1, -1), 12),
        ('RIGHTPADDING', (0, 0), (-1, -1), 12),
        ('TOPPADDING', (0, 0), (-1, -1), 10),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 10),
    ]))

    return table


def generate_question_pdf(question_data, lang='ro'):
    """
    Generate beautiful PDF for a single question (without answer).

    Args:
        question_data: dict with question details
        lang: language code ('ro' or 'en')

    Returns:
        BytesIO: PDF file buffer
    """
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2.5*cm,
        bottomMargin=2*cm
    )

    styles = create_custom_styles()
    story = []

    # Title
    title_text = "Întrebare" if lang == 'ro' else "Question"
    title = Paragraph(title_text, styles['MainTitle'])
    story.append(title)
    story.append(create_decorative_line())
    story.append(Spacer(1, 0.5*cm))

    # Question Type
    q_type = question_data.get('type', '').upper()
    type_label = "Tip" if lang == 'ro' else "Type"
    type_para = Paragraph(
        f"<b>{type_label}:</b> {q_type}",
        styles['SectionTitle']
    )
    story.append(type_para)
    story.append(Spacer(1, 0.3*cm))

    # Question Text
    question_text = (
        question_data.get('question') or
        question_data.get('question_text') or
        question_data.get('text') or
        'N/A'
    )
    question_text = clean_text(question_text)

    question_label = "Întrebare" if lang == 'ro' else "Question"
    story.append(
        Paragraph(f"<b>{question_label}:</b>", styles['SectionTitle']))
    story.append(Spacer(1, 0.2*cm))
    story.append(Paragraph(question_text, styles['QuestionText']))
    story.append(Spacer(1, 0.5*cm))

    # Type-specific content
    if q_type == 'NASH':
        nash_table = format_nash_table(question_data, styles)
        if nash_table:
            matrix_label = "Matricea de plată" if lang == 'ro' else "Payoff Matrix"
            story.append(
                Paragraph(f"<b>{matrix_label}:</b>", styles['SectionTitle']))
            story.append(Spacer(1, 0.3*cm))
            story.append(nash_table)
            story.append(Spacer(1, 0.5*cm))

    elif q_type in ['MINIMAX', 'CSP', 'SEARCH']:
        # Display problem data if available
        problem_data = question_data.get('problem_data')
        if problem_data:
            data_label = "Date problemă" if lang == 'ro' else "Problem Data"
            story.append(
                Paragraph(f"<b>{data_label}:</b>", styles['SectionTitle']))
            story.append(Spacer(1, 0.2*cm))

            if isinstance(problem_data, dict):
                for key, value in problem_data.items():
                    value_text = clean_text(str(value))
                    story.append(Paragraph(
                        f"<b>{key}:</b> {value_text}",
                        styles['QuestionText']
                    ))
            else:
                story.append(Paragraph(
                    clean_text(str(problem_data)),
                    styles['QuestionText']
                ))
            story.append(Spacer(1, 0.5*cm))

    # Answer Section
    answer_label = "Răspunsul tău" if lang == 'ro' else "Your Answer"
    story.append(Paragraph(f"<b>{answer_label}:</b>", styles['SectionTitle']))
    story.append(Spacer(1, 0.3*cm))
    story.append(create_answer_box(height_cm=10))

    # Footer
    story.append(Spacer(1, 1*cm))
    footer_text = "Platformă Inteligență Artificială - Sistem de evaluare automată" if lang == 'ro' else "Artificial Intelligence Platform - Automated Evaluation System"
    story.append(Paragraph(footer_text, styles['Footer']))

    # Build PDF
    doc.build(story)
    buffer.seek(0)
    return buffer


def generate_evaluation_pdf(question_data, user_answer, evaluation, lang='ro'):
    """
    Generate beautiful PDF for evaluation with question, answers, and score.

    Args:
        question_data: dict with question details
        user_answer: dict with user's submitted answer
        evaluation: dict with evaluation results
        lang: language code ('ro' or 'en')

    Returns:
        BytesIO: PDF file buffer
    """
    buffer = BytesIO()
    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=2*cm,
        leftMargin=2*cm,
        topMargin=2.5*cm,
        bottomMargin=2*cm
    )

    styles = create_custom_styles()
    story = []

    # Title
    title_text = "Evaluare Răspuns" if lang == 'ro' else "Answer Evaluation"
    title = Paragraph(title_text, styles['MainTitle'])
    story.append(title)
    story.append(create_decorative_line())
    story.append(Spacer(1, 0.5*cm))

    # Score Section - Prominent display
    score = evaluation.get('score', 0)
    max_score = evaluation.get('max_score', 10)
    score_color = '#27ae60' if score >= max_score * \
        0.7 else '#e67e22' if score >= max_score * 0.5 else '#e74c3c'

    score_style = ParagraphStyle(
        name='ScoreDisplay',
        parent=styles['Score'],
        fontSize=18,
        textColor=colors.HexColor(score_color),
        alignment=TA_CENTER
    )

    score_label = "Scor obținut" if lang == 'ro' else "Score"
    score_text = f"<b>{score_label}: {score}/{max_score}</b>"
    story.append(Paragraph(score_text, score_style))
    story.append(Spacer(1, 0.8*cm))

    # Question Section
    question_text = (
        question_data.get('question') or
        question_data.get('question_text') or
        question_data.get('text') or
        'N/A'
    )
    question_text = clean_text(question_text)

    question_label = "Întrebare" if lang == 'ro' else "Question"
    story.append(
        Paragraph(f"<b>{question_label}:</b>", styles['SectionTitle']))
    story.append(Spacer(1, 0.2*cm))
    story.append(Paragraph(question_text, styles['QuestionText']))
    story.append(Spacer(1, 0.5*cm))

    # Nash table if applicable
    q_type = question_data.get('type', '').upper()
    if q_type == 'NASH':
        nash_table = format_nash_table(question_data, styles)
        if nash_table:
            matrix_label = "Matricea de plată" if lang == 'ro' else "Payoff Matrix"
            story.append(
                Paragraph(f"<b>{matrix_label}:</b>", styles['SectionTitle']))
            story.append(Spacer(1, 0.3*cm))
            story.append(nash_table)
            story.append(Spacer(1, 0.5*cm))

    # User Answer Section
    user_answer_label = "Răspunsul tău" if lang == 'ro' else "Your Answer"
    story.append(
        Paragraph(f"<b>{user_answer_label}:</b>", styles['SectionTitle']))
    story.append(Spacer(1, 0.2*cm))

    user_answer_text = clean_text(str(user_answer.get('answer', 'N/A')))
    story.append(Paragraph(user_answer_text, styles['QuestionText']))
    story.append(Spacer(1, 0.5*cm))

    # Correct Answer Section
    correct_answer = question_data.get(
        'correct_answer') or question_data.get('answer')
    if correct_answer:
        correct_label = "Răspuns corect" if lang == 'ro' else "Correct Answer"
        story.append(
            Paragraph(f"<b>{correct_label}:</b>", styles['SectionTitle']))
        story.append(Spacer(1, 0.2*cm))

        correct_text = clean_text(str(correct_answer))
        correct_style = ParagraphStyle(
            name='CorrectAnswer',
            parent=styles['QuestionText'],
            textColor=colors.HexColor('#27ae60')
        )
        story.append(Paragraph(correct_text, correct_style))
        story.append(Spacer(1, 0.5*cm))

    # Feedback Section
    feedback = evaluation.get('feedback')
    if feedback:
        feedback_label = "Feedback" if lang == 'ro' else "Feedback"
        story.append(
            Paragraph(f"<b>{feedback_label}:</b>", styles['SectionTitle']))
        story.append(Spacer(1, 0.2*cm))

        feedback_text = clean_text(str(feedback))
        story.append(Paragraph(feedback_text, styles['QuestionText']))
        story.append(Spacer(1, 0.5*cm))

    # Explanation Section
    explanation = evaluation.get('explanation')
    if explanation:
        explanation_label = "Explicație" if lang == 'ro' else "Explanation"
        story.append(
            Paragraph(f"<b>{explanation_label}:</b>", styles['SectionTitle']))
        story.append(Spacer(1, 0.2*cm))

        explanation_text = clean_text(str(explanation))
        story.append(Paragraph(explanation_text, styles['QuestionText']))

    # Footer
    story.append(Spacer(1, 1*cm))
    footer_text = "Platformă Inteligență Artificială - Sistem de evaluare automată" if lang == 'ro' else "Artificial Intelligence Platform - Automated Evaluation System"
    story.append(Paragraph(footer_text, styles['Footer']))

    # Build PDF
    doc.build(story)
    buffer.seek(0)
    return buffer
