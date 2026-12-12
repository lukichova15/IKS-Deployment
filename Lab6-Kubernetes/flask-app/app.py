from flask import Flask
import os
import socket

app = Flask(__name__)

@app.route('/')
def home():
    message = os.getenv(
        "APP_MESSAGE",
        "Hello from Flask app on Kubernetes!"
    )

    return f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <title>Kubernetes Lab 6 - Updated</title>
        <style>
            body {{
                font-family: Arial;
                background: #f0f4f8;
                text-align: center;
                padding: 60px;
            }}
            .card {{
                background: white;
                padding: 30px;
                border-radius: 12px;
                max-width: 600px;
                margin: auto;
            }}
            h1 {{ color: #326ce5; }}
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Kubernetes Lab 6 - Updated</h1>
            <h2>{message}</h2>
            <p>Student: Lukichova K. V.</p>
            <p>Group: IK-41</p>
            <p>Version: 2.0</p>
            <p>Pod: {socket.gethostname()}</p>
        </div>
    </body>
    </html>
    """

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
