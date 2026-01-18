from app import create_app

try:
    from waitress import serve
except ImportError:
    raise

app = create_app()

if __name__ == '__main__':
    serve(app, host='0.0.0.0', port=5000)
