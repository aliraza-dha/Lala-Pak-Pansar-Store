from pathlib import Path
from flask import Flask, send_from_directory
import logging

PROJECT_ROOT = Path(__file__).parent.resolve()

app = Flask(__name__, static_folder=str(PROJECT_ROOT), static_url_path="")

logger = logging.getLogger("lala_pak_server")
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")


def safe_send(filename: str):
    """Send a static file from the project root."""
    return send_from_directory(str(PROJECT_ROOT), filename)


@app.route("/")
def home():
    return safe_send("index.html")


@app.route("/products")
def products():
    return safe_send("products.html")


@app.route("/contact")
def contact():
    return safe_send("contact.html")


@app.route("/<path:filename>")
def catch_all(filename: str):
    # Serve any other files (CSS, JS, images) if present in project root.
    return safe_send(filename)


if __name__ == "__main__":
    logger.info("Starting Lala Pak static server at http://127.0.0.1:5000")
    app.run(host="127.0.0.1", port=5000, debug=True)


