import os
from flask import Flask, render_template, request, jsonify

app = Flask(__name__)

@app.route("/")
def home():
    """Renders the main marketing page."""
    return render_template("index.html")

@app.route("/subscribe", methods=["POST"])
def subscribe():
    """Handles the hero section email subscription form."""
    # In a real application, you would save the email to a database
    # or a mailing list service here.
    email = request.form.get("email", "").strip()
    if "@" not in email:
        return jsonify({"message": "Please enter a valid email."}), 400
    print(f"New subscription from: {email}") # Server-side log
    # Return a success response to the client
    return jsonify({"message": "Thank you for subscribing!"}), 200

if __name__ == "__main__":
    app.run(port=int(os.getenv("PORT", 10000)), debug=os.getenv("FLASK_DEBUG") == "1")

