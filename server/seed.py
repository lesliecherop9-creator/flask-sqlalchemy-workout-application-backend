#!/usr/bin/env python3

from app import app
from models import *
from datetime import date

with app.app_context():

    # Delete existing data
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    # Create exercises
    RomanianDeadlift = Exercise(
        name="Romanian Deadlift",
        category="Glutes",
        equipment_needed=False
    )

    Deadbugs = Exercise(
        name="Deadbugs",
        category="Core",
        equipment_needed=False
    )

    hip_thrust = Exercise(
        name="Hip Thrust",
        category="Glutes",
        equipment_needed=True
    )

    # Add exercises to database
    db.session.add_all([RomanianDeadlift, Deadbugs, hip_thrust])
    db.session.commit()

    # Create a workout
    workout = Workout(
        date=date.today(),
        duration_minutes=60,
        notes="Leg day"
    )

    db.session.add(workout)
    db.session.commit()

    # Connect exercises to workout
    workout_RomanianDeadlift = WorkoutExercise(
        workout_id=workout.id,
        exercise_id=.id,
        sets=3,
        reps=12
    )

    workout_Deadbugs = WorkoutExercise(
        workout_id=workout.id,
        exercise_id=Deadbugs.id,
        sets=3,
        reps=10
    )

    workout_hip_thrust = WorkoutExercise(
        workout_id=workout.id,
        exercise_id=hip_thrust.id,
        sets=4,
        reps=12
    )

    db.session.add_all([
        workout_RomanianDeadlift,
        workout_Deadbugs,
        workout_hip_thrust
    ])

    db.session.commit()

    print("Database seeded successfully!")