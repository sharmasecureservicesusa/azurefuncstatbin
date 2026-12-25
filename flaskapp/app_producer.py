import os
from flask import Response, jsonify, render_template
from init_producer import app
import tasks_producer


def stream_template(template_name, **context):
    app.update_template_context(context)
    t = app.jinja_env.get_template(template_name)
    rv = t.stream(context)
    rv.enable_buffering(5)
    return rv


@app.route("/", methods=["GET"])
def index():
    return render_template("producer.html", data=[])


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok", "service": "producer"})


@app.route("/producetasks", methods=["POST"])
def producetasks():
    return Response(stream_template("producer.html", data=tasks_producer.produce_bunch_tasks()))


if __name__ == "__main__":
    host = os.environ.get("PRODUCER_HOST", "0.0.0.0")
    port = int(os.environ.get("PRODUCER_PORT", "5000"))
    app.run(host=host, port=port, debug=False)
