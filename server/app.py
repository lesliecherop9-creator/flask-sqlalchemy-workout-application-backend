from flask import Flask, make_response, request
from flask_migrate import Migrate
from marshmallow import ValidationError

from models import *
from schemas import *

app = Flask(__name__)

app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///app.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# Initialise the database
db.init_app(app)

# Initialise Flask-Migrate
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


# GET a specific workout by ID
@app.route('/workouts/<int:id>', methods=['GET'])
def get_workout(id):

    workout = Workout.query.filter_by(id=id).first()

    if workout is None:
        response = make_response(
            {"error": "Workout not found"},
            404
        )

    else:
        response = make_response(
            workout_schema.dump(workout),
            200
        )

    return response


# POST a new workout
@app.route('/workouts', methods=['POST'])
def create_workout():

    try:
        data = workout_schema.load(request.get_json())

        workout = Workout(**data)

        db.session.add(workout)
        db.session.commit()

        response = make_response(
            workout_schema.dump(workout),
            201
        )

    except ValidationError as error:
        response = make_response(
            {"errors": error.messages},
            400
        )

    except (ValueError, TypeError) as error:
        db.session.rollback()

        response = make_response(
            {"error": str(error)},
            400
        )

    return response


# DELETE a workout
@app.route('/workouts/<int:id>', methods=['DELETE'])
def delete_workout(id):

    workout = Workout.query.filter_by(id=id).first()

    if workout is None:
        response = make_response(
            {"error": "Workout not found"},
            404
        )

    else:
        db.session.delete(workout)
        db.session.commit()

        response = make_response(
            {"message": "Workout deleted successfully"},
            200
        )

    return response


# GET all exercises
@app.route('/exercises', methods=['GET'])
def get_exercises():

    exercises = Exercise.query.all()

    response = make_response(
        exercises_schema.dump(exercises),
        200
    )

    return response


# GET a specific exercise by ID
@app.route('/exercises/<int:id>', methods=['GET'])
def get_exercise(id):

    exercise = Exercise.query.filter_by(id=id).first()

    if exercise is None:
        response = make_response(
            {"error": "Exercise not found"},
            404
        )

    else:
        response = make_response(
            exercise_detail_schema.dump(exercise),
            200
        )

    return response


# POST a new exercise
@app.route('/exercises', methods=['POST'])
def create_exercise():

    try:
        data = exercise_schema.load(request.get_json())

        exercise = Exercise(**data)

        db.session.add(exercise)
        db.session.commit()

        response = make_response(
            exercise_schema.dump(exercise),
            201
        )

    except ValidationError as error:
        response = make_response(
            {"errors": error.messages},
            400
        )

    except (ValueError, TypeError) as error:
        db.session.rollback()

        response = make_response(
            {"error": str(error)},
            400
        )

    except Exception:
        db.session.rollback()

        response = make_response(
            {"error": "Could not create exercise. Check whether the name already exists."},
            400
        )

    return response


# DELETE an exercise
@app.route('/exercises/<int:id>', methods=['DELETE'])
def delete_exercise(id):

    exercise = Exercise.query.filter_by(id=id).first()

    if exercise is None:
        response = make_response(
            {"error": "Exercise not found"},
            404
        )

    else:
        db.session.delete(exercise)
        db.session.commit()

        response = make_response(
            {"message": "Exercise deleted successfully"},
            200
        )

    return response


# POST an exercise into a workout
@app.route(
    '/workouts/<int:workout_id>/exercises/<int:exercise_id>/workout_exercises',
    methods=['POST']
)
def add_exercise_to_workout(workout_id, exercise_id):

    workout = Workout.query.filter_by(id=workout_id).first()
    exercise = Exercise.query.filter_by(id=exercise_id).first()

    if workout is None:
        response = make_response(
            {"error": "Workout not found"},
            404
        )

    elif exercise is None:
        response = make_response(
            {"error": "Exercise not found"},
            404
        )

    else:
        try:
            data = request.get_json() or {}

            data["workout_id"] = workout_id
            data["exercise_id"] = exercise_id

            validated_data = workout_exercise_schema.load(data)

            workout_exercise = WorkoutExercise(**validated_data)

            db.session.add(workout_exercise)
            db.session.commit()

            response = make_response(
                workout_exercise_schema.dump(workout_exercise),
                201
            )

        except ValidationError as error:
            response = make_response(
                {"errors": error.messages},
                400
            )

        except ValueError as error:
            db.session.rollback()

            response = make_response(
                {"error": str(error)},
                400
            )

    return response


if __name__ == '__main__':
    app.run(port=5555, debug=True)