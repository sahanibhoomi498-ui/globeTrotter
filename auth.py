from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash

# Authentication Blueprint
auth_bp = Blueprint("auth", __name__)

# Temporary users storage
# Database connect hone ke baad isko database se replace karenge.
users = {}


# ==============================
# SIGNUP
# ==============================

@auth_bp.route("/signup", methods=["POST"])
def signup():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Request data is required"
        }), 400

    name = data.get("name")
    email = data.get("email")
    password = data.get("password")

    if not name or not email or not password:
        return jsonify({
            "status": "error",
            "message": "Name, email and password are required"
        }), 400

    email = email.lower().strip()

    if email in users:
        return jsonify({
            "status": "error",
            "message": "User already exists"
        }), 409

    users[email] = {
        "name": name,
        "email": email,
        "password": generate_password_hash(password)
    }

    return jsonify({
        "status": "success",
        "message": "Account created successfully",
        "user": {
            "name": name,
            "email": email
        }
    }), 201


# ==============================
# LOGIN
# ==============================

@auth_bp.route("/login", methods=["POST"])
def login():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Request data is required"
        }), 400

    email = data.get("email")
    password = data.get("password")

    if not email or not password:
        return jsonify({
            "status": "error",
            "message": "Email and password are required"
        }), 400

    email = email.lower().strip()

    user = users.get(email)

    if not user:
        return jsonify({
            "status": "error",
            "message": "Invalid email or password"
        }), 401

    if not check_password_hash(user["password"], password):
        return jsonify({
            "status": "error",
            "message": "Invalid email or password"
        }), 401

    return jsonify({
        "status": "success",
        "message": "Login successful",
        "user": {
            "name": user["name"],
            "email": user["email"]
        }
    }), 200