from flask import Blueprint, jsonify, render_template
import random

bp = Blueprint("tools", __name__, url_prefix="/tools")

@bp.route("/")
def tools_home():
    return render_template("tools.html")

@bp.route("/flip")
def flip_coin():
    return jsonify({"result": random.choice(["Heads", "Tails"])})

@bp.route("/roll")
def roll_dice():
    return jsonify({"result": random.randint(1, 6)})

@bp.route("/rng/<int:max_value>")
def rng(max_value):
    return jsonify({"result": random.randint(1, max_value)})