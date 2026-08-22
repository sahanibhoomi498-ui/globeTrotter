from flask import Blueprint, request, jsonify

sharing_bp = Blueprint("sharing", __name__)

shared_trips = []


@sharing_bp.route("/", methods=["POST"])
def share_trip():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Request data is required"
        }), 400

    trip_id = data.get("trip_id")
    shared_with = data.get("shared_with", "")

    if not trip_id:
        return jsonify({
            "status": "error",
            "message": "Trip ID is required"
        }), 400

    share = {
        "id": len(shared_trips) + 1,
        "trip_id": trip_id,
        "shared_with": shared_with
    }

    shared_trips.append(share)

    return jsonify({
        "status": "success",
        "message": "Trip shared successfully",
        "share": share
    }), 201


@sharing_bp.route("/", methods=["GET"])
def get_shared_trips():

    return jsonify({
        "status": "success",
        "shared_trips": shared_trips
    }), 200