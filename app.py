from flask import Flask, jsonify
import os

app = Flask(__name__)


@app.route("/")
def home():
    return """
    <!doctype html>
    <html lang="en">
      <head><meta charset="utf-8"><title>Flask Azure DevOps</title></head>
      <body>
        <h1>Welcome to Python Flask Application!</h1>
        <h2>Successfully deployed to Azure App Service.</h2>
        <p>Build + Test + Deploy CI/CD Pipeline</p>
      </body>
    </html>
    """


@app.route("/health")
def health():
    return jsonify({
        "status": "healthy",
        "application": "Python Flask Application"
    }), 200


@app.route("/api/info")
def info():
    return jsonify({
        "application": "Flask Azure DevOps Demo",
        "version": "1.0.0",
        "environment": os.getenv("APP_ENV", "development")
    })


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=int(os.environ.get("PORT", 5000)),
        debug=False
    )
