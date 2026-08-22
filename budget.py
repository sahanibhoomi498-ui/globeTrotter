from flask import Blueprint, request, jsonify

# Budget Blueprint
budget_bp = Blueprint("budget", __name__)

# Temporary expense storage
expenses = []


# ==============================
# ADD EXPENSE
# ==============================

@budget_bp.route("/", methods=["POST"])
def add_expense():

    data = request.get_json()

    if not data:
        return jsonify({
            "status": "error",
            "message": "Request data is required"
        }), 400

    category = data.get("category")
    amount = data.get("amount")
    description = data.get("description", "")

    if not category or amount is None:
        return jsonify({
            "status": "error",
            "message": "Category and amount are required"
        }), 400

    expense = {
        "id": len(expenses) + 1,
        "category": category,
        "amount": amount,
        "description": description
    }

    expenses.append(expense)

    return jsonify({
        "status": "success",
        "message": "Expense added successfully",
        "expense": expense
    }), 201


# ==============================
# GET BUDGET
# ==============================

@budget_bp.route("/", methods=["GET"])
def get_budget():

    total = sum(float(item["amount"]) for item in expenses)

    return jsonify({
        "status": "success",
        "expenses": expenses,
        "total": total
    }), 200


# ==============================
# DELETE EXPENSE
# ==============================

@budget_bp.route("/<int:expense_id>", methods=["DELETE"])
def delete_expense(expense_id):

    for expense in expenses:

        if expense["id"] == expense_id:

            expenses.remove(expense)

            return jsonify({
                "status": "success",
                "message": "Expense deleted successfully"
            }), 200

    return jsonify({
        "status": "error",
        "message": "Expense not found"
    }), 404