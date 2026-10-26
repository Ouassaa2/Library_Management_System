from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    """Check whether the readers API is running."""
    return jsonify({"status": "healthy"}), 200


@app.route("/readers", methods=["GET"])
def get_readers():
    """Return the readers list."""
    return jsonify([]), 200


@app.route("/api/readers", methods=["GET"])
def get_readers_api():
    """Return the readers list through the API gateway route."""
    return jsonify([]), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
