import json
import os
import uuid
from flask import jsonify, render_template, request
from flask_socketio import join_room
from init_consumer import app, socketio

app.config.setdefault("uid", str(uuid.uuid4()))


@app.route("/", methods=["GET"])
def index():
    tpl = os.path.join(app.template_folder or "", "consumer.html")
    if os.path.isfile(tpl):
        return render_template("consumer.html")
    return jsonify({"service": "consumer", "status": "ok", "uid": app.config["uid"]})


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "consumer"})


def send_message(event, namespace, room, message):
    socketio.emit(event, message, namespace=namespace, room=room)


@app.route("/consumetasks", methods=["POST"])
def consumetasks():
    data = request.get_json(silent=True)
    if data:
        roomid = app.config["uid"]
        send_message(event="msg", namespace="/collectHooks", room=roomid, message=json.dumps(data))
    return "OK"


@socketio.on("connect", namespace="/collectHooks")
def socket_connect():
    print("Client connected to /collectHooks:", request.sid)


@socketio.on("disconnect", namespace="/collectHooks")
def socket_disconnect():
    print("Client disconnected from /collectHooks:", request.sid)


@socketio.on("join_room", namespace="/collectHooks")
def on_room():
    room = str(app.config["uid"])
    join_room(room)


@socketio.on_error_default
def error_handler(e):
    print(f"socket error: {e}")


if __name__ == "__main__":
    host = os.environ.get("CONSUMER_HOST", "127.0.0.1")
    port = int(os.environ.get("CONSUMER_PORT", "5001"))
    socketio.run(app, host=host, port=port, allow_unsafe_werkzeug=True)
