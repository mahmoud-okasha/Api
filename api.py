from flask import Flask, jsonify, request

app = Flask(__name__)

tasks = [{"id": 1, "title": "Learn Flask"}]

@app.get("/tasks")
def get_tasks():
    return jsonify(tasks)

@app.post("/tasks")
def add_task():
    data = request.get_json(silent=True)
    if not isinstance(data, dict) or not data.get("title"):
        return jsonify(error="title is required"), 400

    task = {"id": len(tasks) + 1, "title": data["title"]}
    tasks.append(task)
    return jsonify(task), 201

if __name__ == "__main__":
    app.run(debug=True)
