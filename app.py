from flask import Flask, jsonify

app = Flask(__name__)

users = [
    {"id": 1010020, "name": "Ali", "age": 20},
    {"id": 1010200, "name": "Mina", "age": 40},
    {"id": 3001004, "name": "Siavash", "age": 50}
]

@app.route("/api/users", methods= ['GET'])
def get_users():
    return jsonify(users)

@app.route("/api/users/<int:user_id>", methods= ['GET'])
def get_user(user_id):
    for user in users:
        if user["id"] == user_id :
            return jsonify(user)
        
    return jsonify({"message": "user notfound"}), 404

@app.route("/")
def Home():
    return "Welcome to my first api"

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8000, debug=True)