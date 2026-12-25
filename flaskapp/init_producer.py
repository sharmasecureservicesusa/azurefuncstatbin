import os
from flask import Flask

app = Flask(__name__, template_folder=os.path.dirname(os.path.abspath(__file__)))
app.config.from_object("config")
app.secret_key = app.config["SECRET_KEY"]
