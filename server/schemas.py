from marshmallow import Schema, fields, validate


# EXERCISE SCHEMA
# This schema validates exercise data and converts Exercise objects into JSON.

class ExerciseSchema(Schema):

    # The database generates the ID, so it is only included when returning data.
    id = fields.Int(dump_only=True)

    # Exercise name must be provided and cannot be empty.
    name = fields.Str(
        required=True,
        validate=validate.Length(min=1)
    )

    category = fields.Str(required=True)

    equipment_needed = fields.Bool(required=True)


# Schema for one exercise
exercise_schema = ExerciseSchema()

# Schema for multiple exercises
exercises_schema = ExerciseSchema(many=True)


# WORKOUT SCHEMA
# This schema validates workout data and converts Workout objects into JSON.

class WorkoutSchema(Schema):

    id = fields.Int(dump_only=True)

    date = fields.Date(required=True)

    # Workout duration must be at least one minute.
    duration_minutes = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )

    # Notes are optional.
    notes = fields.Str(allow_none=True)


# Schema for one workout
workout_schema = WorkoutSchema()

# Schema for multiple workouts
workouts_schema = WorkoutSchema(many=True)


# WORKOUT EXERCISE SCHEMA
# This schema validates the information connecting workouts and exercises.
# It also stores the sets, reps and duration for each exercise.

class WorkoutExerciseSchema(Schema):

    id = fields.Int(dump_only=True)

    workout_id = fields.Int(required=True)

    exercise_id = fields.Int(required=True)

    # These values are optional, but if provided, must be greater than zero.
    reps = fields.Int(
        allow_none=True,
        validate=validate.Range(min=1)
    )

    sets = fields.Int(
        allow_none=True,
        validate=validate.Range(min=1)
    )

    duration_seconds = fields.Int(
        allow_none=True,
        validate=validate.Range(min=1)
    )


# Schema for one workout-exercise record
workout_exercise_schema = WorkoutExerciseSchema()

# Schema for multiple workout-exercise records
workout_exercises_schema = WorkoutExerciseSchema(many=True)