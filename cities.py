from flask import Blueprint, request, jsonify

# Cities Blueprint
cities_bp = Blueprint("cities", __name__)

# Temporary cities storage
# Database connect hone ke baad database se replace karenge.
cities = []


# ==============================
# ADD CITY
# ==============================

@cities_bp.route("/", methods=["POST"])
def add_city():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Request data is required"
        }), 400

    name = data.get("name")
    country = data.get("country")
    description = data.get("description", "")

    if not name or not country:
        return jsonify({
            "status": "error",
            "message": "City name and country are required"
        }), 400

    city = {
        "id": len(cities) + 1,
        "name": name,
        "country": country,
        "description": description
    }

    cities.append(city)

    return jsonify({
        "status": "success",
        "message": "City added successfully",
        "city": city
    }), 201


# ==============================
# GET ALL CITIES
# ==============================

@cities_bp.route("/", methods=["GET"])
def get_cities():

    return jsonify({
        "status": "success",
        "cities": cities
    }), 200


# ==============================
# GET SINGLE CITY
# ==============================

@cities_bp.route("/<int:city_id>", methods=["GET"])
def get_city(city_id):

    for city in cities:

        if city["id"] == city_id:

            return jsonify({
                "status": "success",
                "city": city
            }), 200

    return jsonify({
        "status": "error",
        "message": "City not found"
    }), 404


# ==============================
# DELETE CITY
# ==============================

@cities_bp.route("/<int:city_id>", methods=["DELETE"])
def delete_city(city_id):

    for city in cities:

        if city["id"] == city_id:

            cities.remove(city)

            return jsonify({
                "status": "success",
                "message": "City deleted successfully"
            }), 200

    return jsonify({
        "status": "error",
        "message": "City not found"
    }), 404