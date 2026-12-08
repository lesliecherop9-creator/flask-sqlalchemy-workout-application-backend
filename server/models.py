#database tables**
#each class is a table, each db.Column is a column and each object is a row **
#we have 3 tables, workouts, exercises, and workoutexercises**
#workoutexercise links workouts and exercises together, allowing for many-to-many relationships between them. Each workout can have multiple exercises, and each exercise can belong to multiple workouts. The workoutexercise table contains foreign keys referencing the primary keys of the workouts and exercises tables, establishing the relationship between them.**

from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates

db = SQLAlchemy()


class Exercise(db.Model):
    __tablename__ = "exercises"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False, unique=True)
    category = db.Column(db.String, nullable=False)
    equipment_needed = db.Column(db.Boolean, nullable=False, default=False)


class Workout(db.Model):
    __tablename__ = "workouts"

    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False)
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)


class WorkoutExercise(db.Model):
    __tablename__ = "workout_exercises"

    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey("workouts.id"), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey("exercises.id"), nullable=False)
    reps = db.Column(db.Integer)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)


# primary_key= true gives each row a unique id
#nullable = lase means a column cannot be empty
#unique = true means a column cannot have duplicate values
#db.ForeignKey("table_name.column_name") establishes a relationship between tables by referencing the primary key of another table. In this case, workout_id references the id column in the workouts table, and exercise_id references the id column in the exercises table. This allows us to link specific workouts to specific exercises in a many-to-many relationship.
