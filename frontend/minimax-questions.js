// Minimax Questions Page
const MinimaxQuestionsPage = {
    API_BASE_URL: 'http://127.0.0.1:5000/api',
    
    state: {
        questions: [],
        filteredQuestions: null,
        currentQuestionIndex: 0,
        userAnswers: {},
        filters: {
            difficulty: 'all',
            questionType: 'all'
        },
        loading: false,
        error: null,
        lang: 'en'
    },

    // Helper function to escape HTML to prevent XSS attacks
    escapeHtml(text) {
        if (text === null || text === undefined) {
            return '';
        }
        // Convert to string if not already
        const str = String(text);
        const div = document.createElement('div');
        div.textContent = str;
        return div.innerHTML;
    },

    init() {
        this.render();
        this.attachEventListeners();
        this.fetchQuestions();
    },

    render() {
        const app = document.getElementById('app');
        app.innerHTML = `
            <div class="container">
                <h2>Minimax / Alpha-Beta Pruning Questions</h2>
                
                <!-- Filters Section -->
                <div class="filters-section">
                    <div class="filter-group">
                        <label for="difficulty-filter">Difficulty:</label>
                        <select id="difficulty-filter" class="filter-select">
                            <option value="all">All</option>
                            <option value="easy">Easy</option>
                            <option value="medium">Medium</option>
                            <option value="hard">Hard</option>
                        </select>
                    </div>
                    
                    <div class="filter-group">
                        <label for="type-filter">Question Type:</label>
                        <select id="type-filter" class="filter-select">
                            <option value="all">All</option>
                            <option value="mcq">Multiple Choice</option>
                            <option value="open-ended">Open-Ended</option>
                            <option value="coding">Coding</option>
                        </select>
                    </div>
                    
                    <div class="filter-group">
                        <label for="lang-select">Language:</label>
                        <select id="lang-select" class="filter-select">
                            <option value="en">English</option>
                            <option value="ro">Romanian</option>
                        </select>
                    </div>
                    
                    <button id="refresh-btn" class="btn btn-secondary">Refresh Questions</button>
                </div>

                <!-- Loading State -->
                <div id="loading-container" class="loading-state hidden">
                    <div class="spinner"></div>
                    <p>Loading questions...</p>
                </div>

                <!-- Error State -->
                <div id="error-container" class="error-state hidden">
                    <p class="error-message"></p>
                    <button id="retry-btn" class="btn btn-secondary">Retry</button>
                </div>

                <!-- Empty State -->
                <div id="empty-container" class="empty-state hidden">
                    <p>No questions found matching your filters.</p>
                    <p>Try adjusting your filters or refresh to load more questions.</p>
                </div>

                <!-- Questions Container -->
                <div id="questions-container" class="questions-container"></div>

                <!-- Pagination -->
                <div id="pagination-container" class="pagination-container hidden">
                    <button id="load-more-btn" class="btn btn-primary">Load More Questions</button>
                </div>

                <!-- Submit Section -->
                <div id="submit-section" class="submit-section hidden">
                    <button id="check-answers-btn" class="btn btn-success">Check Answers</button>
                </div>

                <!-- Results Section -->
                <div id="results-container" class="results-container hidden"></div>
            </div>
        `;
    },

    attachEventListeners() {
        const difficultyFilter = document.getElementById('difficulty-filter');
        const typeFilter = document.getElementById('type-filter');
        const langSelect = document.getElementById('lang-select');
        const refreshBtn = document.getElementById('refresh-btn');
        const retryBtn = document.getElementById('retry-btn');
        const loadMoreBtn = document.getElementById('load-more-btn');
        const checkAnswersBtn = document.getElementById('check-answers-btn');

        if (difficultyFilter) {
            difficultyFilter.addEventListener('change', (e) => {
                this.state.filters.difficulty = e.target.value;
                this.applyFilters();
            });
        }

        if (typeFilter) {
            typeFilter.addEventListener('change', (e) => {
                this.state.filters.questionType = e.target.value;
                this.applyFilters();
            });
        }

        if (langSelect) {
            langSelect.addEventListener('change', (e) => {
                this.state.lang = e.target.value;
            });
        }

        if (refreshBtn) {
            refreshBtn.addEventListener('click', () => {
                this.fetchQuestions();
            });
        }

        if (retryBtn) {
            retryBtn.addEventListener('click', () => {
                this.fetchQuestions();
            });
        }

        if (loadMoreBtn) {
            loadMoreBtn.addEventListener('click', () => {
                this.loadMoreQuestions();
            });
        }

        if (checkAnswersBtn) {
            checkAnswersBtn.addEventListener('click', () => {
                this.checkAnswers();
            });
        }
    },

    async fetchQuestions() {
        this.state.loading = true;
        this.state.error = null;
        this.updateUI();

        try {
            const response = await fetch(
                `${this.API_BASE_URL}/questions?topic=minimax&lang=${this.state.lang}`
            );
            
            if (!response.ok) {
                throw new Error(`Failed to fetch questions: ${response.status}`);
            }
            
            const data = await response.json();
            this.state.questions = Array.isArray(data) ? data : data.questions || [];
            this.state.loading = false;
            this.applyFilters();
        } catch (error) {
            console.error('Error fetching questions:', error);
            this.state.error = error.message || 'Failed to load questions. Please ensure the backend server is running.';
            this.state.loading = false;
            this.updateUI();
        }
    },

    applyFilters() {
        const filteredQuestions = this.state.questions.filter(question => {
            const difficultyMatch = this.state.filters.difficulty === 'all' || 
                                   question.difficulty === this.state.filters.difficulty;
            const typeMatch = this.state.filters.questionType === 'all' || 
                             question.type === this.state.filters.questionType ||
                             question.question_type === this.state.filters.questionType;
            return difficultyMatch && typeMatch;
        });

        // Store filtered questions for answer checking
        this.state.filteredQuestions = filteredQuestions;
        this.renderQuestions(filteredQuestions);
    },

    renderQuestions(questions) {
        const container = document.getElementById('questions-container');
        const emptyContainer = document.getElementById('empty-container');
        const submitSection = document.getElementById('submit-section');

        if (!questions || questions.length === 0) {
            container.innerHTML = '';
            emptyContainer.classList.remove('hidden');
            submitSection.classList.add('hidden');
            return;
        }

        emptyContainer.classList.add('hidden');
        submitSection.classList.remove('hidden');

        container.innerHTML = questions.map((question, index) => 
            this.renderQuestion(question, index)
        ).join('');

        // Attach event listeners to answer inputs
        this.attachAnswerListeners();
    },

    renderQuestion(question, index) {
        const questionId = `question-${index}`;
        const topic = this.escapeHtml(question.topic || 'minimax');
        const subtopic = this.escapeHtml(question.subtopic || 'general');
        const difficulty = this.escapeHtml(question.difficulty || 'medium');
        const questionType = question.type || question.question_type || 'mcq';
        const questionText = this.escapeHtml(question.question || question.text || question.prompt || '');

        return `
            <div class="question-card" data-question-index="${index}">
                <div class="question-header">
                    <span class="topic-badge">${topic} / ${subtopic}</span>
                    <span class="difficulty-badge difficulty-${difficulty}">${difficulty}</span>
                    <span class="type-badge">${this.escapeHtml(questionType.toUpperCase())}</span>
                </div>
                
                <div class="question-content">
                    <h3 class="question-text">${questionText}</h3>
                    ${this.renderAnswerInput(question, questionId, questionType)}
                </div>

                <div class="feedback-container" id="feedback-${questionId}" style="display: none;"></div>
            </div>
        `;
    },

    renderAnswerInput(question, questionId, questionType) {
        switch (questionType.toLowerCase()) {
            case 'mcq':
            case 'multiple-choice':
                return this.renderMCQInput(question, questionId);
            case 'open-ended':
            case 'text':
                return this.renderOpenEndedInput(questionId);
            case 'coding':
            case 'code':
                return this.renderCodingInput(questionId);
            default:
                return this.renderMCQInput(question, questionId);
        }
    },

    renderMCQInput(question, questionId) {
        const choices = question.choices || question.options || [];
        
        if (choices.length === 0) {
            return `<p class="no-choices">No answer options available.</p>`;
        }

        return `
            <div class="mcq-options">
                ${choices.map((choice, i) => {
                    // Don't escape the raw key for the value attribute
                    const rawChoiceKey = choice.key || choice.id || String.fromCharCode(65 + i);
                    // Escape for display in label
                    const displayChoiceKey = this.escapeHtml(rawChoiceKey);
                    const choiceText = this.escapeHtml(choice.name || choice.text || choice.value || choice);
                    return `
                        <div class="mcq-option">
                            <input 
                                type="radio" 
                                id="${questionId}-option-${i}" 
                                name="${questionId}" 
                                value="${rawChoiceKey}"
                                class="mcq-radio"
                            >
                            <label for="${questionId}-option-${i}" class="mcq-label">
                                <span class="option-key">${displayChoiceKey}.</span> ${choiceText}
                            </label>
                        </div>
                    `;
                }).join('')}
            </div>
        `;
    },

    renderOpenEndedInput(questionId) {
        return `
            <div class="open-ended-input">
                <label for="${questionId}-answer">Your Answer:</label>
                <textarea 
                    id="${questionId}-answer" 
                    class="answer-textarea"
                    rows="5" 
                    placeholder="Type your answer here..."
                ></textarea>
            </div>
        `;
    },

    renderCodingInput(questionId) {
        return `
            <div class="coding-input">
                <label for="${questionId}-code">Your Code:</label>
                <textarea 
                    id="${questionId}-code" 
                    class="code-textarea"
                    rows="10" 
                    placeholder="// Write your code here..."
                    spellcheck="false"
                ></textarea>
            </div>
        `;
    },

    attachAnswerListeners() {
        // Add keyboard navigation support
        const radioInputs = document.querySelectorAll('.mcq-radio');
        radioInputs.forEach(input => {
            input.addEventListener('keydown', (e) => {
                if (e.key === 'Enter' || e.key === ' ') {
                    e.preventDefault();
                    input.checked = true;
                }
            });
        });
    },

    async checkAnswers() {
        // Collect all user answers
        const questionCards = document.querySelectorAll('.question-card');
        const answers = [];
        
        // Use filtered questions if available, otherwise use all questions
        const questionsToCheck = this.state.filteredQuestions || this.state.questions;

        questionCards.forEach((card, index) => {
            const questionIndex = parseInt(card.dataset.questionIndex);
            
            // Bounds check to prevent array access errors
            if (questionIndex < 0 || questionIndex >= questionsToCheck.length) {
                console.error(`Invalid question index: ${questionIndex}`);
                return;
            }
            
            const question = questionsToCheck[questionIndex];
            const questionId = `question-${questionIndex}`;  // Use questionIndex, not index
            const questionType = question.type || question.question_type || 'mcq';

            let userAnswer = null;

            switch (questionType.toLowerCase()) {
                case 'mcq':
                case 'multiple-choice':
                    const selectedOption = document.querySelector(`input[name="${questionId}"]:checked`);
                    userAnswer = selectedOption ? selectedOption.value : null;
                    break;
                case 'open-ended':
                case 'text':
                    const textarea = document.getElementById(`${questionId}-answer`);
                    userAnswer = textarea ? textarea.value : null;
                    break;
                case 'coding':
                case 'code':
                    const codeTextarea = document.getElementById(`${questionId}-code`);
                    userAnswer = codeTextarea ? codeTextarea.value : null;
                    break;
            }

            if (userAnswer) {
                answers.push({
                    questionIndex,
                    question,
                    userAnswer
                });
            }
        });

        if (answers.length === 0) {
            if (typeof NotificationSystem !== 'undefined') {
                NotificationSystem.warning('Please answer at least one question before checking.');
            }
            return;
        }

        // Display feedback for each answer
        // Note: In production, this should call a backend API for validation
        // For now, we do client-side validation as a fallback
        this.displayFeedback(answers);
    },

    displayFeedback(answers) {
        const resultsContainer = document.getElementById('results-container');
        resultsContainer.classList.remove('hidden');

        let correctCount = 0;
        const totalCount = answers.length;

        answers.forEach(({ questionIndex, question, userAnswer }) => {
            const questionId = `question-${questionIndex}`;
            const feedbackContainer = document.getElementById(`feedback-${questionId}`);
            
            if (!feedbackContainer) return;

            // NOTE: Client-side validation for demonstration purposes only
            // In production, the backend should validate answers via POST /api/questions/validate
            // Expected backend response: { isCorrect: boolean, explanation: string }
            const correctAnswer = question.correct_answer || question.answer;
            const isCorrect = userAnswer === correctAnswer;

            if (isCorrect) correctCount++;

            feedbackContainer.style.display = 'block';
            feedbackContainer.innerHTML = `
                <div class="feedback ${isCorrect ? 'feedback-correct' : 'feedback-incorrect'}">
                    <strong>${isCorrect ? '✓ Correct!' : '✗ Incorrect'}</strong>
                    ${!isCorrect && correctAnswer ? `<p>Correct answer: ${this.escapeHtml(correctAnswer)}</p>` : ''}
                    ${question.explanation ? `<p class="explanation">${this.escapeHtml(question.explanation)}</p>` : ''}
                </div>
            `;
        });

        // Display overall score
        const scorePercent = Math.round((correctCount / totalCount) * 100);
        resultsContainer.innerHTML = `
            <div class="results-summary">
                <h3>Results</h3>
                <div class="score-display ${scorePercent >= 70 ? 'score-good' : 'score-poor'}">
                    ${scorePercent}%
                </div>
                <p>${correctCount} out of ${totalCount} correct</p>
            </div>
        `;
        
        // Show success notification
        if (typeof NotificationSystem !== 'undefined') {
            NotificationSystem.success(`Quiz completed! You scored ${scorePercent}%`);
        }
    },

    loadMoreQuestions() {
        // Placeholder for pagination - would fetch more questions from API
        console.log('Load more questions...');
    },

    updateUI() {
        const loadingContainer = document.getElementById('loading-container');
        const errorContainer = document.getElementById('error-container');
        const questionsContainer = document.getElementById('questions-container');

        if (this.state.loading) {
            loadingContainer.classList.remove('hidden');
            errorContainer.classList.add('hidden');
            questionsContainer.innerHTML = '';
        } else if (this.state.error) {
            loadingContainer.classList.add('hidden');
            errorContainer.classList.remove('hidden');
            const errorMessage = errorContainer.querySelector('.error-message');
            if (errorMessage) {
                errorMessage.textContent = this.state.error;
            }
        } else {
            loadingContainer.classList.add('hidden');
            errorContainer.classList.add('hidden');
        }
    }
};

// Export for testing
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { MinimaxQuestionsPage };
}
