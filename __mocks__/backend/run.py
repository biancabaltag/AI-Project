from app import create_app

app = create_app()

if __name__ == '__main__':
    # Running in debug mode is useful for development as it provides detailed error pages
    # and automatically reloads the server when you make changes.
    # For production, you would use a proper WSGI server like Gunicorn or uWSGI.
    app.run(debug=True, port=5000, use_reloader=False)