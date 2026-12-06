import socket
from flask import Flask

app = Flask(__name__)


@app.route("/")
def index():
    return (
        "<h1>Bonjour depuis la plateforme PaaS 🚀</h1>"
        f"<p>Application Flask déployée automatiquement sur <b>{socket.gethostname()}</b>.</p>"
    )


@app.route("/health")
def health():
    return {"status": "ok"}
