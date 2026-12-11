from marshmallow import Schema, fields, validate


# EXERCISE SCHEMA
# This schema validates exercise data and converts Exercise objects into JSON.

class ExerciseSchema(Schema):

    id = fields.Int(dump_only=True)

    name = fields.Str(
        required=True,
        validate=validate.Length(min=1)
    )

    category = fields.Str(required=True)

    equipment_needed = fields.Bool(required=True)


# WORKOUT SUMMARY SCHEMA
# Used when returning workouts associated with an exercise.

class WorkoutSummarySchema(Schema):

    id = fields.Int(dump_only=True)

    date = fields.Date()

    duration_minutes = fields.Int()

    notes = fields.Str(allow_none=True)


# WORKOUT EXERCISE SCHEMA
# Contains information about the connection between workouts and exercises.

class WorkoutExerciseSchema(Schema):

    id = fields.Int(dump_only=True)

    workout_id = fields.Int(required=True)

    exercise_id = fields.Int(required=True)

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


# WORKOUT EXERCISE DETAIL SCHEMA
# Used when returning a workout with its associated exercises.

class WorkoutExerciseDetailSchema(Schema):

    id = fields.Int()

    exercise = fields.Nested(ExerciseSchema)

    reps = fields.Int(allow_none=True)

    sets = fields.Int(allow_none=True)

    duration_seconds = fields.Int(allow_none=True)


# EXERCISE WORKOUT DETAIL SCHEMA
# Used when returning an exercise with its associated workouts.

class ExerciseWorkoutDetailSchema(Schema):

    id = fields.Int()

    workout = fields.Nested(WorkoutSummarySchema)

    reps = fields.Int(allow_none=True)

    sets = fields.Int(allow_none=True)

    duration_seconds = fields.Int(allow_none=True)


# WORKOUT DETAIL SCHEMA

class WorkoutSchema(Schema):

    id = fields.Int(dump_only=True)

    date = fields.Date(required=True)

    duration_minutes = fields.Int(
        required=True,
        validate=validate.Range(min=1)
    )

    notes = fields.Str(allow_none=True)

    workout_exercises = fields.Nested(
        WorkoutExerciseDetailSchema,
        many=True,
        dump_only=True
    )


# EXERCISE DETAIL SCHEMA

class ExerciseDetailSchema(ExerciseSchema):

    workout_exercises = fields.Nested(
        ExerciseWorkoutDetailSchema,
        many=True,
        dump_only=True
    )


# SCHEMA INSTANCES

exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

exercise_detail_schema = ExerciseDetailSchema()
exercises_detail_schema = ExerciseDetailSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)