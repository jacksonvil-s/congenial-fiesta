from flask import Blueprint, jsonify, render_template

bp = Blueprint('games', __name__, url_prefix='/games')

@bp.route('/')
def games():
    return render_template('games.html')

@bp.route('/flappybird')
def flappybird():
    return render_template('flappybird.html')

@bp.route('/nightthief')
def nightthief():
    return render_template('nightthief.html', scratch_id='1225124582')

@bp.route('/violinwithfrank')
def violinwithfrank():
    return render_template('violinwithfrank.html', scratch_id='1214205863')

@bp.route('/paperminecraft')
def paperminecraft():
    return render_template('paperminecraft.html', scratch_id='10128407')