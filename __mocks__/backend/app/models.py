from flask_sqlalchemy import SQLAlchemy

db = SQLAlchemy()

# --- NEW Keyword Model ---

class ProblemKeyword(db.Model):
    """Stores a single keyword for a given problem and language."""
    id = db.Column(db.Integer, primary_key=True)
    problem_type_id = db.Column(db.Integer, db.ForeignKey('problem_type.id'), nullable=False)
    language_code = db.Column(db.String(5), nullable=False) # 'en', 'ro'
    keyword = db.Column(db.String(50), nullable=False)

    def __repr__(self):
        return f'<Keyword "{self.keyword}" for Problem ID {self.problem_type_id}>'

# --- Core, Language-Independent Models ---

class ProblemType(db.Model):
    """Represents a type of search problem, e.g., N-Queens. Contains no text."""
    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(50), nullable=False, unique=True) # e.g., "n_queens"

    # Relationships
    translations = db.relationship('ProblemTypeTranslation', backref='problem_type', lazy='dynamic', cascade="all, delete-orphan")
    instances = db.relationship('InstanceExample', backref='problem_type', lazy='dynamic', cascade="all, delete-orphan")
    info = db.relationship('ProblemInfo', backref='problem_type', uselist=False, lazy=True, cascade="all, delete-orphan")
    # NEW: Add relationship to keywords
    keywords = db.relationship('ProblemKeyword', backref='problem_type', lazy='dynamic', cascade="all, delete-orphan")


    def __repr__(self):
        return f'<ProblemType key="{self.key}">'

# (The rest of the models remain exactly the same)
class Strategy(db.Model):
    """Represents a solving strategy. Contains no text."""
    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(50), nullable=False, unique=True) # e.g., "backtracking"
    is_distractor = db.Column(db.Boolean, default=False, nullable=False)

    # Relationships
    translations = db.relationship('StrategyTranslation', backref='strategy', lazy='dynamic', cascade="all, delete-orphan")

    def __repr__(self):
        return f'<Strategy key="{self.key}">'

class QuestionTemplate(db.Model):
    """Stores a unique template identifier."""
    id = db.Column(db.Integer, primary_key=True)
    key = db.Column(db.String(100), nullable=False, unique=True)
    category = db.Column(db.String(100), nullable=False, default='search_problem_identification')
    
    # Relationships
    translations = db.relationship('QuestionTemplateTranslation', backref='template', lazy='dynamic', cascade="all, delete-orphan")

    def __repr__(self):
        return f'<QuestionTemplate key="{self.key}">'

# --- Linking and Data Tables (Mostly Unchanged) ---

class ProblemInfo(db.Model):
    """Links a problem to its correct strategy."""
    id = db.Column(db.Integer, primary_key=True)
    problem_type_id = db.Column(db.Integer, db.ForeignKey('problem_type.id'), nullable=False, unique=True)
    correct_strategy_id = db.Column(db.Integer, db.ForeignKey('strategy.id'), nullable=False)
    
    # Relationships
    correct_strategy = db.relationship('Strategy', lazy=True)
    translations = db.relationship('ProblemInfoTranslation', backref='info', lazy='dynamic', cascade="all, delete-orphan")

class InstanceExample(db.Model):
    """Stores a unique instance identifier."""
    id = db.Column(db.Integer, primary_key=True)
    problem_type_id = db.Column(db.Integer, db.ForeignKey('problem_type.id'), nullable=False)
    key = db.Column(db.String(100), nullable=False, unique=True)
    
    # Relationships
    translations = db.relationship('InstanceExampleTranslation', backref='instance', lazy='dynamic', cascade="all, delete-orphan")


# --- NEW Translation Tables ---

class ProblemTypeTranslation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    problem_type_id = db.Column(db.Integer, db.ForeignKey('problem_type.id'), nullable=False)
    language_code = db.Column(db.String(5), nullable=False) # 'en', 'ro'
    name = db.Column(db.String(100), nullable=False)
    __table_args__ = (db.UniqueConstraint('problem_type_id', 'language_code', name='_problem_lang_uc'),)

class StrategyTranslation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    strategy_id = db.Column(db.Integer, db.ForeignKey('strategy.id'), nullable=False)
    language_code = db.Column(db.String(5), nullable=False)
    name = db.Column(db.String(100), nullable=False)
    __table_args__ = (db.UniqueConstraint('strategy_id', 'language_code', name='_strategy_lang_uc'),)

class ProblemInfoTranslation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    info_id = db.Column(db.Integer, db.ForeignKey('problem_info.id'), nullable=False)
    language_code = db.Column(db.String(5), nullable=False)
    explanation = db.Column(db.Text, nullable=False)
    __table_args__ = (db.UniqueConstraint('info_id', 'language_code', name='_info_lang_uc'),)

class InstanceExampleTranslation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    instance_id = db.Column(db.Integer, db.ForeignKey('instance_example.id'), nullable=False)
    language_code = db.Column(db.String(5), nullable=False)
    text = db.Column(db.String(200), nullable=False)
    __table_args__ = (db.UniqueConstraint('instance_id', 'language_code', name='_instance_lang_uc'),)

class QuestionTemplateTranslation(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    template_id = db.Column(db.Integer, db.ForeignKey('question_template.id'), nullable=False)
    language_code = db.Column(db.String(5), nullable=False)
    template_text = db.Column(db.String(500), nullable=False)
    __table_args__ = (db.UniqueConstraint('template_id', 'language_code', name='_template_lang_uc'),)

# --- Exam Question Model ---

class Question(db.Model):
    """Stores exam questions for various topics like minimax, alpha-beta pruning, etc."""
    id = db.Column(db.Integer, primary_key=True)
    topic = db.Column(db.String(100), nullable=False, index=True)  # e.g., "minimax"
    subtopic = db.Column(db.String(100), nullable=True, index=True)  # e.g., "alpha-beta", "complexity"
    difficulty = db.Column(db.String(20), nullable=False, index=True)  # "easy", "medium", "hard"
    question_type = db.Column(db.String(50), nullable=False, index=True)  # "mcq", "open-ended", "coding"
    prompt = db.Column(db.Text, nullable=False)
    options = db.Column(db.JSON, nullable=True)  # JSON array for MCQ options
    correct_answer = db.Column(db.Text, nullable=True)  # Answer text or index
    question_metadata = db.Column(db.JSON, nullable=True)  # Additional metadata
    
    def __repr__(self):
        return f'<Question id={self.id} topic="{self.topic}" difficulty="{self.difficulty}">'
    
    def to_dict(self, include_answer=False):
        """Convert question to dictionary for API responses."""
        result = {
            'id': self.id,
            'topic': self.topic,
            'subtopic': self.subtopic,
            'difficulty': self.difficulty,
            'question_type': self.question_type,
            'type': self.question_type,  # Alias for frontend compatibility
            'prompt': self.prompt,
            'question': self.prompt,  # Alias for frontend compatibility
            'choices': self.options,  # Alias for frontend compatibility
            'options': self.options,
            'metadata': self.question_metadata
        }
        if include_answer:
            result['correct_answer'] = self.correct_answer
        return result