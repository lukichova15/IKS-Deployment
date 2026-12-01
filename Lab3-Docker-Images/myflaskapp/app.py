from flask import Flask

app = Flask(__name__)

@app.route("/")
def hello():
    return """
    <h1>Hello from my custom Flask Docker image!</h1>
    <h2>Version 2.0</h2>
    <p>Running on Python 3.11</p>
    """

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
