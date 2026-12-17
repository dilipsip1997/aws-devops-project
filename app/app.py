from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return "Welcome to Dilip's AWS DevOps Project!"

@app.route("/health")
def health():
    return "Application is Healthy", 200

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
