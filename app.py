from flask import Flask
from routes.auth import auth
from routes.dashboard import dash



app = Flask(__name__)

app.secret_key = 'you_cant_guess_the_secret_key'

app.register_blueprint(auth, url_prefix="/auth")
app.register_blueprint(dash, url_prefix="/dashboard")



@app.route("/", methods=["GET"])
def index():
    return "/auth/register -> username - password -> POST\n" \
            "/auth/login -> username - password -> POST\n" \
            "/auth/refresh_token -> refresh_token -> POST\n" \
            "/dashboard/ -> GET\n" \
            "/dashboard/deposit -> amount -> POST\n" \
            "/dashboard/withdraw -> amount -> POST\n" \
            "/dashboard/send_money -> amount - to_username -> POST"
    


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)