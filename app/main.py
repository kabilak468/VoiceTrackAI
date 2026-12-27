
from flask import Flask, jsonify

# Create Flask application
app = Flask(__name__)


# Home route
@app.route("/", methods=["GET"])
def home():

    return jsonify({
        "project": "VoiceTrack AI",
        "message": "Welcome to VoiceTrack AI!",
        "status": "Running"
    })


# Health check route
@app.route("/health", methods=["GET"])
def health_check():

    return jsonify({
        "status": "healthy",
        "application": "VoiceTrack AI",
        "version": "1.0.0"
    })


# Run application
if __name__ == "__main__":

    app.run(
        host="127.0.0.1",
        port=5000,
        debug=True
    )
