"""
AI Types Question Service - Generates and evaluates AI classification questions
Based on: Reactive Machines, Limited Memory, Theory of Mind, Self-Aware AI
"""

import random


class AITypesService:
    """Service for AI Types (Introduction course) questions"""

    # Question bank with scenarios and correct AI type
    QUESTION_BANK = [
        {
            "key": "chess_program",
            "scenario_en": "A program capable of playing chess by evaluating board positions and choosing optimal moves",
            "scenario_ro": "Un program capabil să joace șah prin evaluarea pozițiilor pe tablă și alegerea mutărilor optime",
            "correct_type": "reactive",
            "explanation_en": "Chess programs are Reactive Machines - they analyze the current board state and produce optimal moves based on rules and evaluation functions, without learning from past games.",
            "explanation_ro": "Programele de șah sunt Mașini Reactive - analizează starea curentă a tablei și produc mutări optime bazate pe reguli și funcții de evaluare, fără a învăța din jocurile anterioare."
        },
        {
            "key": "chatgpt",
            "scenario_en": "ChatGPT - a conversational AI that improves responses based on training data and user interactions",
            "scenario_ro": "ChatGPT - un AI conversațional care îmbunătățește răspunsurile bazat pe date de antrenament și interacțiuni cu utilizatori",
            "correct_type": "limited_memory",
            "explanation_en": "ChatGPT uses Limited Memory AI - it adapts using past experiences (training data) to improve future responses, using LSTM and transformer models.",
            "explanation_ro": "ChatGPT folosește AI cu Memorie Limitată - se adaptează folosind experiențe trecute (date de antrenament) pentru a îmbunătăți răspunsurile viitoare, folosind modele LSTM și transformer."
        },
        {
            "key": "recommendation",
            "scenario_en": "Netflix recommendation system that learns viewing patterns to suggest personalized content",
            "scenario_ro": "Sistemul de recomandări Netflix care învață pattern-urile de vizionare pentru a sugera conținut personalizat",
            "correct_type": "limited_memory",
            "explanation_en": "Recommendation systems use Limited Memory - they learn from user behavior history using reinforcement learning to improve future suggestions.",
            "explanation_ro": "Sistemele de recomandări folosesc Memorie Limitată - învață din istoricul comportamentului utilizatorului folosind reinforcement learning pentru a îmbunătăți sugestiile viitoare."
        },
        {
            "key": "spam_filter",
            "scenario_en": "Email spam filter that classifies messages based on learned patterns from past emails",
            "scenario_ro": "Filtru de spam email care clasifică mesajele bazat pe pattern-uri învățate din email-uri anterioare",
            "correct_type": "limited_memory",
            "explanation_en": "Spam filters are Limited Memory AI - they learn from past examples to classify future emails, improving accuracy over time.",
            "explanation_ro": "Filtrele de spam sunt AI cu Memorie Limitată - învață din exemple trecute pentru a clasifica email-uri viitoare, îmbunătățind acuratețea în timp."
        },
        {
            "key": "thermostat",
            "scenario_en": "Smart thermostat that adjusts temperature based on current sensor readings and predefined rules",
            "scenario_ro": "Termostat inteligent care ajustează temperatura bazat pe citirile senzorilor și reguli predefinite",
            "correct_type": "reactive",
            "explanation_en": "Simple thermostats are Reactive Machines - they respond to current temperature readings using predefined rules, without learning patterns.",
            "explanation_ro": "Termostatele simple sunt Mașini Reactive - răspund la citirile curente de temperatură folosind reguli predefinite, fără a învăța pattern-uri."
        },
        {
            "key": "facial_recognition",
            "scenario_en": "Facial recognition system that matches current face image against a database",
            "scenario_ro": "Sistem de recunoaștere facială care potrivește imaginea feței curente cu o bază de date",
            "correct_type": "reactive",
            "explanation_en": "Facial recognition systems are Reactive Machines - they process current input (face image) using neural networks to produce output (match), without memory of past recognitions.",
            "explanation_ro": "Sistemele de recunoaștere facială sunt Mașini Reactive - procesează input-ul curent (imaginea feței) folosind rețele neuronale pentru a produce output (potrivire), fără memorie a recunoașterilor trecute."
        },
        {
            "key": "self_driving",
            "scenario_en": "Self-driving car that learns from driving experiences to improve navigation decisions",
            "scenario_ro": "Mașină autonomă care învață din experiențele de conducere pentru a îmbunătăți deciziile de navigare",
            "correct_type": "limited_memory",
            "explanation_en": "Self-driving cars use Limited Memory - they learn from past driving data using reinforcement learning to improve future decisions.",
            "explanation_ro": "Mașinile autonome folosesc Memorie Limitată - învață din datele de conducere anterioare folosind reinforcement learning pentru a îmbunătăți deciziile viitoare."
        },
        {
            "key": "game_ai",
            "scenario_en": "Video game AI that learns player strategies and adapts its tactics over multiple matches",
            "scenario_ro": "AI pentru jocuri video care învață strategiile jucătorului și își adaptează tacticile pe parcursul mai multor meciuri",
            "correct_type": "limited_memory",
            "explanation_en": "Adaptive game AI uses Limited Memory - it learns from player behavior using genetic algorithms or reinforcement learning to improve tactics.",
            "explanation_ro": "AI-ul adaptiv pentru jocuri folosește Memorie Limitată - învață din comportamentul jucătorului folosind algoritmi genetici sau reinforcement learning pentru a îmbunătăți tacticile."
        },
        {
            "key": "voice_assistant",
            "scenario_en": "Voice assistant that recognizes speech patterns and executes commands based on current input",
            "scenario_ro": "Asistent vocal care recunoaște pattern-uri de vorbire și execută comenzi bazate pe input-ul curent",
            "correct_type": "reactive",
            "explanation_en": "Basic voice command systems are Reactive Machines - they process current audio input using neural networks to execute commands, without learning user preferences.",
            "explanation_ro": "Sistemele de comenzi vocale de bază sunt Mașini Reactive - procesează input-ul audio curent folosind rețele neuronale pentru a executa comenzi, fără a învăța preferințele utilizatorului."
        },
        {
            "key": "trading_bot",
            "scenario_en": "Stock trading bot that learns from market patterns to optimize investment strategies",
            "scenario_ro": "Bot de tranzacționare acțiuni care învață din pattern-urile pieței pentru a optimiza strategiile de investiție",
            "correct_type": "limited_memory",
            "explanation_en": "Trading bots use Limited Memory - they learn from historical market data using reinforcement learning to improve trading decisions.",
            "explanation_ro": "Boții de tranzacționare folosesc Memorie Limitată - învață din datele istorice ale pieței folosind reinforcement learning pentru a îmbunătăți deciziile de tranzacționare."
        },
        {
            "key": "emotion_ai",
            "scenario_en": "AI system capable of understanding and predicting human emotions and behavioral patterns",
            "scenario_ro": "Sistem AI capabil să înțeleagă și să prezică emoțiile umane și pattern-urile comportamentale",
            "correct_type": "theory_of_mind",
            "explanation_en": "This represents Theory of Mind AI - capable of analyzing and predicting human mental states, emotions, and behavior.",
            "explanation_ro": "Aceasta reprezintă AI Teoria Minții - capabil să analizeze și să prezică stările mentale umane, emoțiile și comportamentul."
        },
        {
            "key": "conscious_ai",
            "scenario_en": "Hypothetical AI system capable of self-reflection, setting its own goals, and modifying its behavior autonomously",
            "scenario_ro": "Sistem AI ipotetic capabil de autoreflecție, stabilirea propriilor obiective și modificarea autonomă a comportamentului",
            "correct_type": "self_aware",
            "explanation_en": "This represents Self-Aware AI - capable of consciousness, self-reflection, and autonomous goal-setting. Currently theoretical.",
            "explanation_ro": "Aceasta reprezintă AI Auto-Conștient - capabil de conștiență, autoreflecție și stabilirea autonomă de obiective. Momentan teoretic."
        }
    ]

    # AI type definitions for options
    AI_TYPES = {
        "en": {
            "reactive": "Reactive Machines",
            "limited_memory": "Limited Memory",
            "theory_of_mind": "Theory of Mind",
            "self_aware": "Self-Aware"
        },
        "ro": {
            "reactive": "Mașini Reactive",
            "limited_memory": "Memorie Limitată",
            "theory_of_mind": "Teoria Minții",
            "self_aware": "Auto-Conștient"
        }
    }

    def generate_ai_types_question(self, language_code='en'):
        """Generate a random AI types classification question"""
        question = random.choice(self.QUESTION_BANK)

        lang = 'ro' if language_code == 'ro' else 'en'
        scenario_key = f'scenario_{lang}'
        explanation_key = f'explanation_{lang}'

        # Build options list (all 4 types)
        options = []
        for type_key, type_name in self.AI_TYPES[lang].items():
            options.append({
                'key': type_key,
                'name': type_name,
                'is_correct': (type_key == question['correct_type'])
            })

        # Shuffle options to randomize order
        random.shuffle(options)

        return {
            'topic': 'ai_types',
            'type': 'ai_types',
            'question_key': question['key'],
            'scenario': question[scenario_key],
            'question': f"{question[scenario_key]}. What type of AI is this?" if lang == 'en' else f"{question[scenario_key]}. Ce tip de AI este acesta?",
            'options': options,
            'correct_answer': question['correct_type'],
            'explanation': question[explanation_key],
            'language': language_code
        }

    def evaluate_ai_types_answer(self, question_key, user_answer_key, user_explanation, language_code='en'):
        """Evaluate user's answer to AI types question"""

        # Find the question
        question = next(
            (q for q in self.QUESTION_BANK if q['key'] == question_key), None)
        if not question:
            return {
                'error': 'Question not found',
                'score_percent': 0
            }

        is_correct = (user_answer_key == question['correct_type'])

        lang = 'ro' if language_code == 'ro' else 'en'
        explanation_key = f'explanation_{lang}'

        # Calculate score
        score = 100 if is_correct else 0

        # Explanation quality bonus (if correct and explanation provided)
        if is_correct and user_explanation and len(user_explanation.strip()) > 20:
            # Small bonus for detailed explanation
            score = min(100, score + 0)  # No bonus, just acknowledgment

        correct_type_name = self.AI_TYPES[lang][question['correct_type']]
        user_type_name = self.AI_TYPES[lang].get(user_answer_key, 'Unknown')

        feedback = ""
        if is_correct:
            feedback = "Correct! " if lang == 'en' else "Corect! "
        else:
            feedback = f"Incorrect. " if lang == 'en' else f"Incorect. "

        feedback += question[explanation_key]

        return {
            'is_correct_choice': is_correct,
            'score_percent': score,
            'user_answer': {'key': user_answer_key, 'name': user_type_name},
            'correct_answer': {'key': question['correct_type'], 'name': correct_type_name},
            'golden_explanation': question[explanation_key],
            'feedback': feedback,
            'scenario': question[f'scenario_{lang}']
        }


# Singleton instance
ai_types_service = AITypesService()
