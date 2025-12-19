#!/usr/bin/env python3

from app import app
from models import db, Exercise, Workout, WorkoutExercise
from datetime import date

with app.app_context():

    # Reset data and add new example data, committing to db
    print("Clearing existing data...")
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()
    
    print("Creating exercises...")
    
    # Create exercises
    pushups = Exercise(
        name="Push-ups",
        category="Strength",
        equipment_needed=False
    )
    
    squats = Exercise(
        name="Squats",
        category="Strength",
        equipment_needed=False
    )
    
    running = Exercise(
        name="Running",
        category="Cardio",
        equipment_needed=False
    )
    
    yoga = Exercise(
        name="Yoga Flow",
        category="Flexibility",
        equipment_needed=False
    )
    
    deadlifts = Exercise(
        name="Deadlifts",
        category="Strength",
        equipment_needed=True
    )
    
    cycling = Exercise(
        name="Cycling",
        category="Cardio",
        equipment_needed=True
    )
    
    plank = Exercise(
        name="Plank",
        category="Strength",
        equipment_needed=False
    )
    
    db.session.add_all([pushups, squats, running, yoga, deadlifts, cycling, plank])
    db.session.commit()
    
    print("Creating workouts...")
    
    # Create workouts
    workout1 = Workout(
        date=date(2025, 12, 15),
        duration_minutes=45,
        notes="Great morning workout! Felt energized."
    )
    
    workout2 = Workout(
        date=date(2025, 12, 16),
        duration_minutes=60,
        notes="Leg day - tough but rewarding"
    )
    
    workout3 = Workout(
        date=date(2025, 12, 17),
        duration_minutes=30,
        notes="Quick cardio session"
    )
    
    workout4 = Workout(
        date=date(2025, 12, 18),
        duration_minutes=50,
        notes="Full body workout with stretching"
    )
    
    db.session.add_all([workout1, workout2, workout3, workout4])
    db.session.commit()
    
    print("Creating workout-exercise associations...")
    
    # Add exercises to workouts with reps/sets/duration
    we1 = WorkoutExercise(
        workout_id=workout1.id,
        exercise_id=pushups.id,
        reps=15,
        sets=3
    )
    
    we2 = WorkoutExercise(
        workout_id=workout1.id,
        exercise_id=plank.id,
        duration_seconds=60,
        sets=3
    )
    
    we3 = WorkoutExercise(
        workout_id=workout2.id,
        exercise_id=squats.id,
        reps=20,
        sets=4
    )
    
    we4 = WorkoutExercise(
        workout_id=workout2.id,
        exercise_id=deadlifts.id,
        reps=10,
        sets=3
    )
    
    we5 = WorkoutExercise(
        workout_id=workout3.id,
        exercise_id=running.id,
        duration_seconds=1800  # 30 minutes
    )
    
    we6 = WorkoutExercise(
        workout_id=workout4.id,
        exercise_id=pushups.id,
        reps=12,
        sets=4
    )
    
    we7 = WorkoutExercise(
        workout_id=workout4.id,
        exercise_id=squats.id,
        reps=15,
        sets=3
    )
    
    we8 = WorkoutExercise(
        workout_id=workout4.id,
        exercise_id=yoga.id,
        duration_seconds=600  # 10 minutes
    )
    
    db.session.add_all([we1, we2, we3, we4, we5, we6, we7, we8])
    db.session.commit()
    
    print("Seed data created successfully!")
    print(f"Created {Exercise.query.count()} exercises")
    print(f"Created {Workout.query.count()} workouts")
    print(f"Created {WorkoutExercise.query.count()} workout-exercise associations")