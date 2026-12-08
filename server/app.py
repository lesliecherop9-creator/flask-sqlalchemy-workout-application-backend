from flask import Flask, make_response, request
from flask_migrate import Migrate

from models import *
from schemas import *

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db.init_app(app)

migrate = Migrate(app, db)


# GET all workouts
@app.route('/workouts', methods=['GET'])
def get_workouts():

    workouts = Workout.query.all()

    response = make_response(
        workouts_schema.dump(workouts),
        200
    )

    return response


if __name__ == '__main__':
    app.run(port=5555, debug=True)