from flask import Flask

app = Flask(__name__)

# Register API routes after the Flask app exists.
# note: noqa is to stop the linter from screaming
# cause importing after declaring flask app no likey
from . import predict, health  # noqa: E402,F401
