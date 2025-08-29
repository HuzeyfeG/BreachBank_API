from flask import Blueprint, request, make_response, jsonify
from db_manager import db
from utils import access_token_required



dash = Blueprint("dashboard", __name__)



@dash.route("/", methods=["GET"])
@access_token_required
def dashboard(current_user):
    user_balance = db.get_balance(current_user)
    return make_response(jsonify({"username": current_user, "balance": user_balance}), 200)


@dash.route("/deposit", methods=["POST"])
@access_token_required
def deposit(current_user):
    data = request.get_json()

    check_result = db.deposit(current_user, data.get("amount"))
    if not check_result:
        return make_response({"message": "Something went wrong!!!"}, 422)
    
    return make_response({"message": "Deposit Completed!"}, 200)


@dash.route("/withdraw", methods=["POST"])
@access_token_required
def withdraw(current_user):
    data = request.get_json()

    check_result = db.withdraw(current_user, data.get("amount"))
    if not check_result:
        return make_response({"message": "Something went wrong!!!"}, 422)
    
    return make_response({"message": "Withdraw Completed!"}, 200)


@dash.route("/send_money", methods=["POST"])
@access_token_required
def send_money(current_user):
    data = request.get_json()

    if current_user == data.get("to_username"):
        return make_response({"message": "You can't send money to yourself!!!"}, 422)

    check_username = db.is_username_exist(data.get("to_username"))
    if not check_username:
        return make_response(jsonify({"message": "User Not Found"}), 404)
    
    check_result = db.send_money(current_user, data.get("amount"), data.get("to_username"))
    if not check_result:
        return make_response({"message": "Something went wrong!!!"}, 422)
    
    return make_response({"message": "Money Sending Completed!"}, 200)