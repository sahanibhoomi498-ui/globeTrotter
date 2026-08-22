from flask import Blueprint, request, jsonify

activities_bp = Blueprint("activities", __name__)

activities = []


@activities_bp.route("/", methods=["POST"])
def add_activity():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Request data is required"
        }), 400

    name = data.get("name")
    city = data.get("city")
    category = data.get("category", "")
    cost = data.get("cost", 0)

    if not name or not city:
        return jsonify({
            "status": "error",
            "message": "Activity name and city are required"
        }), 400

    activity = {
        "id": len(activities) + 1,
        "name": name,
        "city": city,
        "category": category,
        "cost": cost
    }

    activities.append(activity)

    return jsonify({
        "status": "success",
        "message": "Activity added successfully",
        "activity": activity
    }), 201


@activities_bp.route("/", methods=["GET"])
def get_activities():

    return jsonify({
        "status": "success",
        "activities": activities
    }), 200