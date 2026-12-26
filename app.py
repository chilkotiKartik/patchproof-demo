import os

from flask import Flask, Response, abort, request


def create_app(base):
    app = Flask(__name__)

    @app.get("/download")
    def download():
        name = request.args.get("name", "")
        path = os.path.realpath(os.path.join(base, name))
        if os.path.commonpath([base, path]) != base:
            abort(404)
        if not os.path.isfile(path):
            abort(404)
        with open(path) as f:
            return Response(f.read(), mimetype="text/plain")

    return app
