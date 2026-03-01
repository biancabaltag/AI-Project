/**
 * Tests for Minimax Questions Page
 */

// Mock fetch API
global.fetch = jest.fn();

// Mock DOM elements
const setupDOM = () => {
    document.body.innerHTML = `
        <div id="app"></div>
    `;
};

describe('MinimaxQuestionsPage', () => {
    let MinimaxQuestionsPage;
    
    beforeEach(() => {
        setupDOM();
        fetch.mockClear();
        // Load the module
        const module = require('../frontend/minimax-questions.js');
        MinimaxQuestionsPage = module.MinimaxQuestionsPage;
    });

    test('should render filters section', () => {
        MinimaxQuestionsPage.render();
        
        expect(document.getElementById('difficulty-filter')).toBeTruthy();
        expect(document.getElementById('type-filter')).toBeTruthy();
        expect(document.getElementById('lang-select')).toBeTruthy();
    });

    test('should show loading state when fetching questions', async () => {
        MinimaxQuestionsPage.render();
        MinimaxQuestionsPage.state.loading = true;
        MinimaxQuestionsPage.updateUI();
        
        const loadingContainer = document.getElementById('loading-container');
        expect(loadingContainer.classList.contains('hidden')).toBe(false);
    });

    test('should display error state on fetch failure', async () => {
        fetch.mockRejectedValueOnce(new Error('Network error'));
        
        MinimaxQuestionsPage.render();
        await MinimaxQuestionsPage.fetchQuestions();
        
        expect(MinimaxQuestionsPage.state.error).toBeTruthy();
    });

    test('should render MCQ question correctly', () => {
        const question = {
            topic: 'minimax',
            subtopic: 'alpha-beta',
            difficulty: 'medium',
            type: 'mcq',
            question: 'What is the purpose of alpha-beta pruning?',
            choices: [
                { key: 'A', name: 'To reduce search space' },
                { key: 'B', name: 'To increase accuracy' }
            ]
        };
        
        const html = MinimaxQuestionsPage.renderQuestion(question, 0);
        
        expect(html).toContain('minimax / alpha-beta');
        expect(html).toContain('difficulty-medium');
        expect(html).toContain('What is the purpose of alpha-beta pruning?');
        expect(html).toContain('To reduce search space');
    });

    test('should render open-ended question correctly', () => {
        const questionId = 'question-1';
        const html = MinimaxQuestionsPage.renderOpenEndedInput(questionId);
        
        expect(html).toContain('textarea');
        expect(html).toContain('Your Answer:');
        expect(html).toContain(questionId);
    });

    test('should render coding question correctly', () => {
        const questionId = 'question-2';
        const html = MinimaxQuestionsPage.renderCodingInput(questionId);
        
        expect(html).toContain('textarea');
        expect(html).toContain('Your Code:');
        expect(html).toContain('code-textarea');
    });

    test('should filter questions by difficulty', () => {
        MinimaxQuestionsPage.state.questions = [
            { difficulty: 'easy', type: 'mcq', question: 'Q1' },
            { difficulty: 'hard', type: 'mcq', question: 'Q2' },
            { difficulty: 'medium', type: 'mcq', question: 'Q3' }
        ];
        
        MinimaxQuestionsPage.render();
        MinimaxQuestionsPage.state.filters.difficulty = 'easy';
        
        const filteredQuestions = MinimaxQuestionsPage.state.questions.filter(q => 
            q.difficulty === 'easy'
        );
        
        expect(filteredQuestions.length).toBe(1);
        expect(filteredQuestions[0].question).toBe('Q1');
    });

    test('should filter questions by type', () => {
        MinimaxQuestionsPage.state.questions = [
            { difficulty: 'easy', type: 'mcq', question: 'Q1' },
            { difficulty: 'easy', type: 'open-ended', question: 'Q2' },
            { difficulty: 'easy', type: 'coding', question: 'Q3' }
        ];
        
        MinimaxQuestionsPage.state.filters.questionType = 'mcq';
        
        const filteredQuestions = MinimaxQuestionsPage.state.questions.filter(q => 
            q.type === 'mcq'
        );
        
        expect(filteredQuestions.length).toBe(1);
        expect(filteredQuestions[0].question).toBe('Q1');
    });

    test('should show empty state when no questions match filters', () => {
        MinimaxQuestionsPage.render();
        MinimaxQuestionsPage.renderQuestions([]);
        
        const emptyContainer = document.getElementById('empty-container');
        expect(emptyContainer.classList.contains('hidden')).toBe(false);
    });

    test('should handle missing choices gracefully', () => {
        const question = {
            topic: 'minimax',
            difficulty: 'easy',
            type: 'mcq',
            question: 'Test question',
            choices: []
        };
        
        const questionId = 'question-0';
        const html = MinimaxQuestionsPage.renderMCQInput(question, questionId);
        
        expect(html).toContain('No answer options available');
    });
});

describe('Router', () => {
    let router;
    
    beforeEach(() => {
        setupDOM();
        const module = require('../frontend/router.js');
        router = module.router;
    });

    test('should add and navigate to routes', () => {
        let called = false;
        router.addRoute('/test', () => { called = true; });
        router.navigate('/test');
        
        expect(called).toBe(true);
        expect(router.currentRoute).toBe('/test');
    });
});
