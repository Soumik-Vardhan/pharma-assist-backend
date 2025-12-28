from flask import Flask, request, jsonify
from flask_cors import CORS
import firebase_admin
from firebase_admin import credentials, auth
import os
import json 
from dotenv import load_dotenv

load_dotenv()  
app = Flask(__name__)
CORS(app)


service_account_info = json.loads(
    os.environ["FIREBASE_SERVICE_ACCOUNT_JSON"]
)

cred = credentials.Certificate(service_account_info)
firebase_admin.initialize_app(cred)
def verify_token(req):
    auth_header = req.headers.get("Authorization")
    if not auth_header:
        return None

    token = auth_header.split(" ")[1]
    decoded_token = auth.verify_id_token(token)
    return decoded_token

@app.route("/api/protected")
def protected():
    user = verify_token(request)
    if not user:
        return jsonify({"error": "Unauthorized"}), 401

    return jsonify({
        "uid": user["uid"],
        "email": user.get("email")
    })
@app.route("/")
def home():
    return "<h1>Hello from server!</h1>"
if __name__ == "__main__":
    app.run()
