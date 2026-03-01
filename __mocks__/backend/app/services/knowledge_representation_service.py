"""
Knowledge Representation Question Service - Generates and evaluates KR questions
Based on: Taxonomies, Semantic Networks, Ontologies, Semantic Web
"""

import random


class KnowledgeRepresentationService:
    """Service for Knowledge Representation (curs9) questions"""

    # Question bank with scenarios and correct answers
    QUESTION_BANK = [
        {
            "key": "is_a_properties",
            "question_en": "The IS-A relation in taxonomies has which mathematical properties?",
            "question_ro": "Relația IS-A din taxonomii are care proprietăți matematice?",
            "options_en": [
                {"key": "asymmetric_irreflexive_transitive", "name": "Asymmetric, irreflexive, transitive"},
                {"key": "symmetric_reflexive_transitive", "name": "Symmetric, reflexive, transitive"},
                {"key": "asymmetric_reflexive_connected", "name": "Asymmetric, reflexive, connected"},
                {"key": "symmetric_irreflexive_connected", "name": "Symmetric, irreflexive, connected"}
            ],
            "options_ro": [
                {"key": "asymmetric_irreflexive_transitive", "name": "Asimetrică, ireflexivă, tranzitivă"},
                {"key": "symmetric_reflexive_transitive", "name": "Simetrică, reflexivă, tranzitivă"},
                {"key": "asymmetric_reflexive_connected", "name": "Asimetrică, reflexivă, conexă"},
                {"key": "symmetric_irreflexive_connected", "name": "Simetrică, ireflexivă, conexă"}
            ],
            "correct": "asymmetric_irreflexive_transitive",
            "explanation_en": "IS-A is asymmetric (if bear IS-A mammal, mammal is NOT IS-A bear), irreflexive (bear is NOT IS-A bear), and transitive (if black bear IS-A bear and bear IS-A mammal, then black bear IS-A mammal). This makes it a strict order relation.",
            "explanation_ro": "IS-A este asimetrică (dacă urs IS-A mamifer, mamifer NU este IS-A urs), ireflexivă (urs NU este IS-A urs), și tranzitivă (dacă urs negru IS-A urs și urs IS-A mamifer, atunci urs negru IS-A mamifer). Aceasta o face o relație de ordine strictă."
        },
        {
            "key": "semantic_networks_advantage",
            "question_en": "What is the main advantage of semantic networks over taxonomies?",
            "question_ro": "Care este avantajul principal al rețelelor semantice față de taxonomii?",
            "options_en": [
                {"key": "multiple_relations", "name": "Can represent multiple types of semantic relations, not just IS-A"},
                {"key": "faster_search", "name": "Faster search algorithms"},
                {"key": "less_memory", "name": "Require less memory storage"},
                {"key": "language_dependent", "name": "Are language-dependent for better localization"}
            ],
            "options_ro": [
                {"key": "multiple_relations", "name": "Pot reprezenta multiple tipuri de relații semantice, nu doar IS-A"},
                {"key": "faster_search", "name": "Algoritmi de căutare mai rapizi"},
                {"key": "less_memory", "name": "Necesită mai puțină memorie"},
                {"key": "language_dependent", "name": "Sunt dependente de limbă pentru localizare mai bună"}
            ],
            "correct": "multiple_relations",
            "explanation_en": "Semantic networks extend taxonomies by allowing multiple types of semantic relations (has, lives_in, eats, etc.), not just IS-A. This provides much greater expressiveness for knowledge representation.",
            "explanation_ro": "Rețelele semantice extind taxonomiile permițând multiple tipuri de relații semantice (has, lives_in, eats, etc.), nu doar IS-A. Aceasta oferă o expresivitate mult mai mare pentru reprezentarea cunoașterii."
        },
        {
            "key": "wordnet_relation",
            "question_en": "In WordNet, the relation 'whisper - speak' is an example of which type?",
            "question_ro": "În WordNet, relația 'whisper - speak' este un exemplu de ce tip?",
            "options_en": [
                {"key": "troponymy", "name": "Troponymy (manner of)"},
                {"key": "hyponymy", "name": "Hyponymy (IS-A)"},
                {"key": "meronymy", "name": "Meronymy (part of)"},
                {"key": "entailment", "name": "Entailment (requires)"}
            ],
            "options_ro": [
                {"key": "troponymy", "name": "Troponimie (manieră de)"},
                {"key": "hyponymy", "name": "Hiponimie (IS-A)"},
                {"key": "meronymy", "name": "Meronimie (parte din)"},
                {"key": "entailment", "name": "Antrenare (necesită)"}
            ],
            "correct": "troponymy",
            "explanation_en": "Troponymy identifies a manner of performing an action. Whispering is a specific manner of speaking, so 'whisper' is a troponym of 'speak'.",
            "explanation_ro": "Troponimia identifică o manieră de a efectua o acțiune. A șopti este o manieră specifică de a vorbi, deci 'whisper' este un troponim al lui 'speak'."
        },
        {
            "key": "semantic_triplet",
            "question_en": "A semantic triplet in ontologies consists of:",
            "question_ro": "Un triplet semantic în ontologii constă din:",
            "options_en": [
                {"key": "concept_relation_concept", "name": "Relation(Concept A, Concept B)"},
                {"key": "subject_verb_object", "name": "Subject-Verb-Object"},
                {"key": "class_property_value", "name": "Class-Property-Value"},
                {"key": "node_edge_weight", "name": "Node-Edge-Weight"}
            ],
            "options_ro": [
                {"key": "concept_relation_concept", "name": "Relație(Concept A, Concept B)"},
                {"key": "subject_verb_object", "name": "Subiect-Verb-Object"},
                {"key": "class_property_value", "name": "Clasă-Proprietate-Valoare"},
                {"key": "node_edge_weight", "name": "Nod-Muchie-Greutate"}
            ],
            "correct": "concept_relation_concept",
            "explanation_en": "A semantic triplet is the fundamental building block of ontologies: Relation(Concept A, Concept B). Any knowledge can be represented using these triplets.",
            "explanation_ro": "Un triplet semantic este blocul fundamental al ontologiilor: Relație(Concept A, Concept B). Orice cunoștință poate fi reprezentată folosind aceste triplete."
        },
        {
            "key": "ontology_expressiveness",
            "question_en": "Which statement about ontology expressiveness is TRUE?",
            "question_ro": "Care afirmație despre expresivitatea ontologiilor este ADEVĂRATĂ?",
            "options_en": [
                {"key": "unlimited", "name": "Ontologies have unlimited expressiveness - anything can be represented"},
                {"key": "only_structured", "name": "Only structured, logical knowledge can be represented"},
                {"key": "no_metaphors", "name": "Metaphors and subjective concepts cannot be represented"},
                {"key": "only_taxonomies", "name": "Only IS-A hierarchies can be represented"}
            ],
            "options_ro": [
                {"key": "unlimited", "name": "Ontologiile au expresivitate nelimitată - orice poate fi reprezentat"},
                {"key": "only_structured", "name": "Doar cunoștințe structurate, logice pot fi reprezentate"},
                {"key": "no_metaphors", "name": "Metaforele și conceptele subiective nu pot fi reprezentate"},
                {"key": "only_taxonomies", "name": "Doar ierarhii IS-A pot fi reprezentate"}
            ],
            "correct": "unlimited",
            "explanation_en": "Ontologies have unlimited expressiveness: anything can be included as a concept/instance, concepts can have any properties, any semantic relation can be included. However, semantic parasitism and subjectivity remain challenges.",
            "explanation_ro": "Ontologiile au expresivitate nelimitată: orice poate fi inclus ca concept/instanță, conceptele pot avea orice proprietăți, orice relație semantică poate fi inclusă. Totuși, parazitismul semantic și subiectivitatea rămân provocări."
        },
        {
            "key": "daemons",
            "question_en": "What are daemons in semantic networks?",
            "question_ro": "Ce sunt daemon-urile în rețelele semantice?",
            "options_en": [
                {"key": "procedures", "name": "Procedures used to automatically maintain and enhance the network"},
                {"key": "malicious_code", "name": "Malicious code that corrupts the network"},
                {"key": "root_nodes", "name": "Root nodes in the conceptual network"},
                {"key": "error_handlers", "name": "Error handling mechanisms"}
            ],
            "options_ro": [
                {"key": "procedures", "name": "Proceduri folosite pentru a menține și îmbunătăți automat rețeaua"},
                {"key": "malicious_code", "name": "Cod malicios care corupe rețeaua"},
                {"key": "root_nodes", "name": "Noduri rădăcină în rețeaua conceptuală"},
                {"key": "error_handlers", "name": "Mecanisme de gestionare a erorilor"}
            ],
            "correct": "procedures",
            "explanation_en": "Daemons are procedures used to automatically maintain and enhance a semantic network. For example, a daemon can infer size(Fluffy, medium) if Fluffy IS-A animal and length is between 50-100.",
            "explanation_ro": "Daemon-urile sunt proceduri folosite pentru a menține și îmbunătăți automat o rețea semantică. De exemplu, un daemon poate infera size(Fluffy, medium) dacă Fluffy IS-A animal și lungimea este între 50-100."
        },
        {
            "key": "semantic_parasitism",
            "question_en": "What is semantic parasitism in knowledge representation?",
            "question_ro": "Ce este parazitismul semantic în reprezentarea cunoașterii?",
            "options_en": [
                {"key": "external_semantics", "name": "Externally inferred semantics (e.g., metaphors require external context)"},
                {"key": "duplicate_concepts", "name": "Duplicate concepts in the ontology"},
                {"key": "circular_references", "name": "Circular IS-A relationships"},
                {"key": "missing_properties", "name": "Concepts without properties"}
            ],
            "options_ro": [
                {"key": "external_semantics", "name": "Semantică inferată extern (ex: metaforele necesită context extern)"},
                {"key": "duplicate_concepts", "name": "Concepte duplicate în ontologie"},
                {"key": "circular_references", "name": "Relații IS-A circulare"},
                {"key": "missing_properties", "name": "Concepte fără proprietăți"}
            ],
            "correct": "external_semantics",
            "explanation_en": "Semantic parasitism refers to externally inferred semantics. For example, the metaphor 'semantic parasitism' itself requires external knowledge to understand whether it's positive or negative in the context of ontologies.",
            "explanation_ro": "Parazitismul semantic se referă la semantică inferată extern. De exemplu, metafora 'parazitism semantic' însăși necesită cunoștințe externe pentru a înțelege dacă este pozitivă sau negativă în contextul ontologiilor."
        },
        {
            "key": "frames_definition",
            "question_en": "Semantic frames are identified by:",
            "question_ro": "Frame-urile semantice sunt identificate prin:",
            "options_en": [
                {"key": "action_or_reference", "name": "An action (event) OR a type reference"},
                {"key": "only_actions", "name": "Only actions/events"},
                {"key": "only_objects", "name": "Only object references"},
                {"key": "relations", "name": "Semantic relations only"}
            ],
            "options_ro": [
                {"key": "action_or_reference", "name": "O acțiune (eveniment) SAU o referință de tip"},
                {"key": "only_actions", "name": "Doar acțiuni/evenimente"},
                {"key": "only_objects", "name": "Doar referințe la obiecte"},
                {"key": "relations", "name": "Doar relații semantice"}
            ],
            "correct": "action_or_reference",
            "explanation_en": "Semantic frames are identified by an action/event (like 'to drive' with agent, object, etc.) OR a type reference (like 'Cat' frame with name, age, weight).",
            "explanation_ro": "Frame-urile semantice sunt identificate printr-o acțiune/eveniment (cum ar fi 'a conduce' cu agent, obiect, etc.) SAU o referință de tip (cum ar fi frame-ul 'Cat' cu nume, vârstă, greutate)."
        },
        {
            "key": "ontology_limitations",
            "question_en": "Can all domain-specific knowledge be represented in an ontology?",
            "question_ro": "Poate toată cunoașterea specifică unui domeniu să fie reprezentată într-o ontologie?",
            "options_en": [
                {"key": "no_subjective", "name": "No - semantic subjectivity and parasitism create limitations"},
                {"key": "yes_unlimited", "name": "Yes - ontologies have unlimited expressiveness"},
                {"key": "only_logical", "name": "Only logical, non-subjective knowledge can be represented"},
                {"key": "depends_size", "name": "Depends on ontology size and complexity"}
            ],
            "options_ro": [
                {"key": "no_subjective", "name": "Nu - subiectivitatea și parazitismul semantic creează limitări"},
                {"key": "yes_unlimited", "name": "Da - ontologiile au expresivitate nelimitată"},
                {"key": "only_logical", "name": "Doar cunoștințe logice, non-subiective pot fi reprezentate"},
                {"key": "depends_size", "name": "Depinde de dimensiunea și complexitatea ontologiei"}
            ],
            "correct": "no_subjective",
            "explanation_en": "While ontologies have unlimited expressiveness, semantic subjectivity (different semantics for different contexts) and semantic parasitism (externally inferred semantics like metaphors) create practical limitations. Not all knowledge can be fully captured.",
            "explanation_ro": "Deși ontologiile au expresivitate nelimitată, subiectivitatea semantică (semantică diferită pentru contexte diferite) și parazitismul semantic (semantică inferată extern cum ar fi metaforele) creează limitări practice. Nu toată cunoașterea poate fi capturată complet."
        },
        {
            "key": "knowledge_vs_intelligence",
            "question_en": "According to the course, what is the relationship between knowledge and intelligence?",
            "question_ro": "Conform cursului, care este relația dintre cunoaștere și inteligență?",
            "options_en": [
                {"key": "knowledge_supplements", "name": "Knowledge supplements intelligence - intelligence is the question, knowledge is the answer"},
                {"key": "same_thing", "name": "Knowledge and intelligence are the same thing"},
                {"key": "intelligence_irrelevant", "name": "Intelligence is irrelevant if you have knowledge"},
                {"key": "knowledge_creates", "name": "Knowledge creates intelligence"}
            ],
            "options_ro": [
                {"key": "knowledge_supplements", "name": "Cunoașterea suplimentează inteligența - inteligența este întrebarea, cunoașterea este răspunsul"},
                {"key": "same_thing", "name": "Cunoașterea și inteligența sunt același lucru"},
                {"key": "intelligence_irrelevant", "name": "Inteligența este irelevantă dacă ai cunoaștere"},
                {"key": "knowledge_creates", "name": "Cunoașterea creează inteligența"}
            ],
            "correct": "knowledge_supplements",
            "explanation_en": "Intelligence is asking the right question, knowledge is having the right answer. Knowledge supplements intelligence and can supplement slow or insufficient intelligence (e.g., chatbot templates for Turing test).",
            "explanation_ro": "Inteligența este a pune întrebarea corectă, cunoașterea este a avea răspunsul corect. Cunoașterea suplimentează inteligența și poate suplimenta o inteligență lentă sau insuficientă (ex: șabloane chatbot pentru testul Turing)."
        },
        {
            "key": "inheritance",
            "question_en": "What happens with relations in semantic networks?",
            "question_ro": "Ce se întâmplă cu relațiile în rețelele semantice?",
            "options_en": [
                {"key": "inherited", "name": "Relations are inherited through IS-A connections"},
                {"key": "not_inherited", "name": "Relations must be explicitly defined for each concept"},
                {"key": "only_properties", "name": "Only properties are inherited, not relations"},
                {"key": "random", "name": "Inheritance is random and unpredictable"}
            ],
            "options_ro": [
                {"key": "inherited", "name": "Relațiile sunt moștenite prin conexiuni IS-A"},
                {"key": "not_inherited", "name": "Relațiile trebuie definite explicit pentru fiecare concept"},
                {"key": "only_properties", "name": "Doar proprietățile sunt moștenite, nu relațiile"},
                {"key": "random", "name": "Moștenirea este aleatorie și imprevizibilă"}
            ],
            "correct": "inherited",
            "explanation_en": "Relations are inherited in semantic networks. For example: IS-A(cat, mammal) AND IS-A(mammal, animal) => IS-A(cat, animal). This allows efficient reasoning and query answering.",
            "explanation_ro": "Relațiile sunt moștenite în rețelele semantice. De exemplu: IS-A(pisică, mamifer) AND IS-A(mamifer, animal) => IS-A(pisică, animal). Aceasta permite raționament eficient și răspunsuri la întrebări."
        },
        {
            "key": "semantic_web",
            "question_en": "What is the main difference between the classic web and the semantic web?",
            "question_ro": "Care este diferența principală între web-ul clasic și web-ul semantic?",
            "options_en": [
                {"key": "machine_readable", "name": "Semantic web uses machine-readable metadata and linked data"},
                {"key": "faster_speed", "name": "Semantic web is faster"},
                {"key": "more_security", "name": "Semantic web has better security"},
                {"key": "different_protocol", "name": "Uses a different network protocol"}
            ],
            "options_ro": [
                {"key": "machine_readable", "name": "Web-ul semantic folosește metadate lizibile de mașină și date legate"},
                {"key": "faster_speed", "name": "Web-ul semantic este mai rapid"},
                {"key": "more_security", "name": "Web-ul semantic are securitate mai bună"},
                {"key": "different_protocol", "name": "Folosește un protocol de rețea diferit"}
            ],
            "correct": "machine_readable",
            "explanation_en": "The semantic web uses machine-readable metadata (JSON-LD, Open Graph) and linked data ontologies (Schema.org, DBpedia) to enable computers to understand and process web content, not just display it.",
            "explanation_ro": "Web-ul semantic folosește metadate lizibile de mașină (JSON-LD, Open Graph) și ontologii de date legate (Schema.org, DBpedia) pentru a permite calculatoarelor să înțeleagă și să proceseze conținutul web, nu doar să-l afișeze."
        }
    ]

    def generate_kr_question(self, language_code='en'):
        """Generate a random Knowledge Representation question"""
        question = random.choice(self.QUESTION_BANK)
        
        lang = 'ro' if language_code == 'ro' else 'en'
        question_key = f'question_{lang}'
        options_key = f'options_{lang}'
        explanation_key = f'explanation_{lang}'
        
        # Get options for this language
        options = question[options_key].copy()
        
        # Shuffle options to randomize order
        random.shuffle(options)
        
        return {
            'topic': 'knowledge_representation',
            'type': 'knowledge_representation',
            'question_key': question['key'],
            'question': question[question_key],
            'options': options,
            'correct_answer': question['correct'],
            'explanation': question[explanation_key],
            'language': language_code
        }

    def evaluate_kr_answer(self, question_key, user_answer_key, user_explanation, language_code='en'):
        """Evaluate user's answer to Knowledge Representation question"""
        
        # Find the question
        question = next((q for q in self.QUESTION_BANK if q['key'] == question_key), None)
        if not question:
            return {
                'error': 'Question not found',
                'score_percent': 0
            }
        
        is_correct = (user_answer_key == question['correct'])
        
        lang = 'ro' if language_code == 'ro' else 'en'
        options_key = f'options_{lang}'
        explanation_key = f'explanation_{lang}'
        
        # Calculate score
        score = 100 if is_correct else 0
        
        # Find option names
        correct_option = next((opt for opt in question[options_key] if opt['key'] == question['correct']), None)
        user_option = next((opt for opt in question[options_key] if opt['key'] == user_answer_key), None)
        
        correct_name = correct_option['name'] if correct_option else 'Unknown'
        user_name = user_option['name'] if user_option else 'Unknown'
        
        feedback = ""
        if is_correct:
            feedback = "Correct! " if lang == 'en' else "Corect! "
        else:
            feedback = f"Incorrect. " if lang == 'en' else f"Incorect. "
        
        feedback += question[explanation_key]
        
        return {
            'is_correct_choice': is_correct,
            'score_percent': score,
            'user_answer': {'key': user_answer_key, 'name': user_name},
            'correct_answer': {'key': question['correct'], 'name': correct_name},
            'golden_explanation': question[explanation_key],
            'feedback': feedback,
            'question': question[f'question_{lang}']
        }


# Singleton instance
kr_service = KnowledgeRepresentationService()
