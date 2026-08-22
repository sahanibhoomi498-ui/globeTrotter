from flask import Blueprint, request, jsonify

# Trips Blueprint
trips_bp = Blueprint("trips", __name__)

# Temporary trip storage
# Database connect hone ke baad database se replace karenge.
trips = []

# ==============================
# CREATE TRIP
# ==============================

@trips_bp.route("/", methods=["POST"])
def create_trip():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Request data is required"
        }), 400

    name = data.get("name")
    start_date = data.get("start_date")
    end_date = data.get("end_date")
    description = data.get("description", "")

    if not name or not start_date or not end_date:
        return jsonify({
            "status": "error",
            "message": "Trip name, start date and end date are required"
        }), 400

    trip = {
        "id": len(trips) + 1,
        "name": name,
        "start_date": start_date,
        "end_date": end_date,
        "description": description
    }

    trips.append(trip)

    return jsonify({
        "status": "success",
        "message": "Trip created successfully",
        "trip": trip
    }), 201


# ==============================
# GET ALL TRIPS
# ==============================

@trips_bp.route("/", methods=["GET"])
def get_trips():

    return jsonify({
        "status": "success",
        "trips": trips
    }), 200


# ==============================
# GET SINGLE TRIP
# ==============================

@trips_bp.route("/<int:trip_id>", methods=["GET"])
def get_trip(trip_id):

    for trip in trips:
        if trip["id"] == trip_id:
            return jsonify({
                "status": "success",
                "trip": trip
            }), 200

    return jsonify({
        "status": "error",
        "message": "Trip not found"
    }), 404


# ==============================
# DELETE TRIP
# ==============================

@trips_bp.route("/<int:trip_id>", methods=["DELETE"])
def delete_trip(trip_id):

    for trip in trips:
        if trip["id"] == trip_id:
            trips.remove(trip)

            return jsonify({
                "status": "success",
                "message": "Trip deleted successfully"
            }), 200

    return jsonify({
        "status": "error",
        "message": "Trip not found"
    }), 404