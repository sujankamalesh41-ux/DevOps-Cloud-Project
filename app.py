from flask import Flask, render_template
app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
    <head>
        <title>DevOps Cloud Project</title>
    </head>
    <body>
        <h1>Automated Cloud Infrastructure</h1>
        <h2>Deployment and Monitoring System</h2>
        <h3>Application Status: Running</h3>
        <p>Welcome to DevOps Project!</p>
    </body>
    </html>
    """

@app.route("/health")
def health():
    return {"status": "Healthy"}

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)