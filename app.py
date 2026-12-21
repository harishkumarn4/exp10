from flask import Flask
import os

app = Flask(__name__)

@app.route("/")
def home():
    version = os.getenv("APP_VERSION", "v1.0")
    return f"""
    <html>
        <head>
            <title>Student Container App</title>
        </head>
        <body style="font-family: Arial; text-align: center; padding: 50px;">
            <h1>Hello Students!</h1>
            <h2>Running Container Build: {version}</h2>
            <p>Welcome to our Jenkins CI/CD Docker Pipeline.</p>
            <p>Status: Application Running Successfully!</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
