# DATABASE TABLES
# Each class is a table, each db.Column is a column and each object is a row.
# We have 3 tables: workouts, exercises, and workout_exercises.
#
# WorkoutExercise links workouts and exercises together, allowing for
# many-to-many relationships between them. Each workout can have multiple
# exercises, and each exercise can belong to multiple workouts.
#
# The workout_exercises table contains foreign keys referencing the primary
# keys of the workouts and exercises tables, establishing the relationship
# between them.

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
from sqlalchemy import CheckConstraint

db = SQLAlchemy()


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False, unique=True)
    category = db.Column(db.String, nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False, default=False)

    # Relationship between exercises and workout_exercises.
    # This allows us to access the associated workout_exercises
    # for a given exercise.
    # back_populates specifies the corresponding relationship
    # in the WorkoutExercise model, enabling access from both sides.
    #
    # cascade deletes associated workout_exercises when an exercise is deleted.
    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="exercise",
        cascade="all, delete-orphan"
    )

    # Validation of exercise name
    @validates("name")
    def validate_name(self, key, name):
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Exercise name cannot be empty")
        return name


class Workout(db.Model):
    __tablename__ = "workouts"

    # CheckConstraint ensures that workout duration is greater than zero.
    __table_args__ = (
        CheckConstraint("duration_minutes > 0"),
    )

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)

    # Relationship between workouts and workout_exercises.
    # This allows us to access all workout_exercises associated with a workout.
    #
    # cascade deletes associated workout_exercises when a workout is deleted.
    workout_exercises = db.relationship(
        "WorkoutExercise",
        back_populates="workout",
        cascade="all, delete-orphan"
    )

    # Validation of workout duration
    @validates("duration_minutes")
    def validate_duration(self, key, duration):
        if duration <= 0:
            raise ValueError("Duration must be greater than zero")
        return duration


class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"

    # These constraints ensure that sets, reps and duration are positive
    # whenever values are provided.
    __table_args__ = (
        CheckConstraint("sets IS NULL OR sets > 0"),
        CheckConstraint("reps IS NULL OR reps > 0"),
        CheckConstraint("duration_seconds IS NULL OR duration_seconds > 0"),
    )

    id = db.Column(db.Integer, primary_key=True)

    workout_id = db.Column(
        db.Integer,
        db.ForeignKey("workouts.id"),
        nullable=False
    )

    exercise_id = db.Column(
        db.Integer,
        db.ForeignKey("exercises.id"),
        nullable=False
    )

    reps = db.Column(db.Integer)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)

    # Relationship with Workout
    workout = db.relationship(
        "Workout",
        back_populates="workout_exercises"
    )

    # Relationship with Exercise
    exercise = db.relationship(
        "Exercise",
        back_populates="workout_exercises"
    )

    # Validation of sets, reps and duration
    @validates("sets", "reps", "duration_seconds")
    def validate_positive_values(self, key, value):
        if value is not None and value <= 0:
            raise ValueError(f"{key} must be greater than zero")
        return value


# primary_key=True gives each row a unique ID.
# nullable=False means a column cannot be empty.
# unique=True means a column cannot contain duplicate values.
# db.ForeignKey("table_name.column_name") establishes a relationship
# between tables by referencing the primary key of another table.
# In this case, workout_id references the id column in the workouts table,
# and exercise_id references the id column in the exercises table.
# This allows us to link specific workouts and exercises.
# db.relationship() allows us to access related objects in Python.
# back_populates connects relationships on both sides.
# @validates() allows us to check values before they are stored.
# CheckConstraint() ensures that values meet specified conditions at the database level.