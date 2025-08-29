from flask import request, make_response, jsonify
from flask import current_app as app
from functools import wraps
import jwt
import datetime



def create_tokens(username):
    exp_time = datetime.datetime.now(tz=datetime.timezone.utc)

    access_token = jwt.encode({
            "username": username, 
            "exp": exp_time + datetime.timedelta(minutes=15)
        }, 
        app.secret_key, algorithm="HS256"
    )
    refresh_token = jwt.encode({
            "username": username, 
            "exp": exp_time + datetime.timedelta(days=7)
        }, 
        app.secret_key, algorithm="HS256"
    )
    
    return {"access_token": access_token, "refresh_token": refresh_token}


def access_token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        access_token = request.headers.get('Authorization')

        if not access_token:
            response = make_response(jsonify({"message": "Token is missing!"}))
            response.status_code = 401
            return response
        
        access_token = access_token.split(" ")[1]
        try:
            data = jwt.decode(access_token, app.secret_key, algorithms=["HS256"])
            current_user = data["username"]
        except jwt.ExpiredSignatureError:
            response = make_response(jsonify({"message": "Token has expired!"}))
            response.status_code = 401
            return response
        except jwt.InvalidTokenError:
            response = make_response(jsonify({"message": "Token is invalid!"}))
            response.status_code = 400
            return response
        
        return f(current_user, *args, **kwargs)
    
    return decorated


def refresh_token_required(f):
    @wraps(f)
    def decorated(*args, **kwargs):
        data = request.get_json()

        if not data or not data.get("refresh_token"):
            response = make_response(jsonify({"message": "Refresh Token is missing!"}))
            response.status_code = 401
            return response
        
        data = jwt.decode(data.get("refresh_token"), app.secret_key, algorithms=["HS256"])
        current_user = data["username"]

        return f(create_tokens(current_user), *args, **kwargs)
    
    return decorated
