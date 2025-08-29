from flask import Blueprint, request, make_response, jsonify
from db_manager import db
from utils import create_tokens, refresh_token_required



auth = Blueprint("auth", __name__)



@auth.route("/register", methods=["POST"])
def register():
    data = request.get_json()

    if not data or not data.get("username") or not data.get("password"):
        return make_response(jsonify({"message": "Username and password required!"}), 400)
    
    check_username = db.is_username_exist(data.get("username"))
    if check_username:
        return make_response(jsonify({"message": "User already exists!"}), 409)
    
    if len(data.get("password")) != 6 or not str(data.get("password")).isdigit():
        return make_response({"message": "Password must be 6 long integer-only!"}, 400)
    
    db.create_user(data.get("username"), data.get("password"))
    return make_response(jsonify({"message": "Registered Succesfully!"}), 201)


@auth.route("/login", methods=["POST"])
def login():
    data = request.get_json()

    if not data or not data.get("username") or not data.get("password"):
        return make_response(jsonify({"message": "Username and password required!"}), 400)
    
    if len(data.get("password")) != 6 or not str(data.get("password")).isdigit():
        return make_response({"message": "Password must be 6 long integer-only!"}, 400)

    check_user = db.is_user_exist(data.get("username"), data.get("password"))
    if not check_user:
        return make_response(jsonify({"message": "User Not Found"}), 404)
    
    return make_response(jsonify(create_tokens(data.get("username"))), 200)


@auth.route("/refresh_token", methods=["POST"])
@refresh_token_required
def refresh_token(tokens):
    return make_response(jsonify(tokens), 200)