import os
from flask import Flask
from flask_socketio import SocketIO

app = Flask(__name__, template_folder=os.path.dirname(os.path.abspath(__file__)))
app.config.from_object("config")
app.secret_key = app.config["SECRET_KEY"]

broker_url = app.config.get("BROKER_URL") or None
socketio = SocketIO(app, message_queue=broker_url)
