// Simple client-side router
class Router {
    constructor() {
        this.routes = {};
        this.currentRoute = null;
    }

    addRoute(path, handler) {
        this.routes[path] = handler;
    }

    navigate(path) {
        const handler = this.routes[path];
        if (handler) {
            this.currentRoute = path;
            handler();
        } else {
            console.error(`Route not found: ${path}`);
        }
    }

    init() {
        // Handle initial route from hash
        const hash = window.location.hash.slice(1) || '/';
        this.navigate(hash);

        // Listen for hash changes
        window.addEventListener('hashchange', () => {
            const newHash = window.location.hash.slice(1) || '/';
            this.navigate(newHash);
        });
    }
}

// Create router instance
const router = typeof window !== 'undefined' ? new Router() : null;

// Export for testing
if (typeof module !== 'undefined' && module.exports) {
    module.exports = { Router, router: new Router() };
}
