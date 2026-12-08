"""REST API for the Library Management System."""

import json
import logging
from pathlib import Path

from flask import Flask, jsonify

app = Flask(__name__)

LOG_FILE_NAME='appLog.log'
# Configure logging to record application events.
logging.basicConfig(filename=LOG_FILE_NAME,
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
)

logger = logging.getLogger(__name__)

# Locate books.txt relative to this Python file.
BOOKS_FILE = Path(__file__).resolve().parent / "books.txt"

@app.route("/health", methods=["GET"])
def health():
    """Return the health status of the application."""
    return jsonify({"status": "healthy"}), 200

@app.route("/books", methods=["GET"])
def get_books():
    """Return the list of books stored in books.txt."""
    logger.info("GET /books request received")

    try:
        with BOOKS_FILE.open("r", encoding="utf-8") as file:
            books = json.load(file)

        if not isinstance(books, list):
            logger.error("Invalid data format: books.json must contain a list")
            return jsonify({"error": "Invalid books data format"}), 500

        logger.info("GET /books completed successfully: %d books returned", len(books))
        return jsonify(books), 200

    except FileNotFoundError:
        logger.exception("Books data file was not found")
        return jsonify({"error": "Books data file not found"}), 500

    except json.JSONDecodeError:
        logger.exception("Books data file contains invalid JSON")
        return jsonify({"error": "Invalid books data format"}), 500


if __name__ == "__main__":
    #app.run(host="0.0.0.0", port=5000, debug=False)
    app.run(host="127.0.0.1", port=5000, debug=False)
