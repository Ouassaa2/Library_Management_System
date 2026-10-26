from flask import Flask, jsonify

app = Flask(__name__)


@app.route("/health", methods=["GET"])
def health():
    """Check whether the staff API is running."""
    return jsonify({"status": "healthy"}), 200


@app.route("/staff", methods=["GET"])
def get_staff():
    """Return the staff list."""
    return jsonify([]), 200


@app.route("/api/staff", methods=["GET"])
def get_staff_api():
    """Return the staff list through the API gateway route."""
    return jsonify([]), 200


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=False)
