from flask import Blueprint, request, jsonify


# ==========================================
# SAFETY BLUEPRINT
# ==========================================

safety_bp = Blueprint("safety", __name__)


# Temporary emergency contacts storage
# Database connect hone ke baad database se replace karenge.
contacts = []


# ==========================================
# ADD EMERGENCY CONTACT
# ==========================================

@safety_bp.route("/contacts", methods=["POST"])
def add_contact():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Request data is required"
        }), 400

    name = data.get("name")
    phone = data.get("phone")

    if not name or not phone:
        return jsonify({
            "status": "error",
            "message": "Name and phone are required"
        }), 400

    contact = {
        "id": len(contacts) + 1,
        "name": name,
        "phone": phone
    }

    contacts.append(contact)

    return jsonify({
        "status": "success",
        "message": "Emergency contact added successfully",
        "contact": contact
    }), 201


# ==========================================
# GET EMERGENCY CONTACTS
# ==========================================

@safety_bp.route("/contacts", methods=["GET"])
def get_contacts():

    return jsonify({
        "status": "success",
        "contacts": contacts
    }), 200


# ==========================================
# DELETE EMERGENCY CONTACT
# ==========================================

@safety_bp.route("/contacts/<int:contact_id>", methods=["DELETE"])
def delete_contact(contact_id):

    for contact in contacts:

        if contact["id"] == contact_id:

            contacts.remove(contact)

            return jsonify({
                "status": "success",
                "message": "Emergency contact deleted successfully"
            }), 200

    return jsonify({
        "status": "error",
        "message": "Emergency contact not found"
    }), 404