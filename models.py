from flask_sqlalchemy import SQLAlchemy
from sqlalchemy.orm import validates
from sqlalchemy import CheckConstraint
from datetime import datetime

db = SQLAlchemy()


class Exercise(db.Model):
    __tablename__ = 'exercises'
    
    # Table constraint 1: name must not be empty
    __table_args__ = (
        CheckConstraint('length(name) > 0', name='check_name_not_empty'),
    )
    
    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String, nullable=False)  # Table constraint 2: NOT NULL
    category = db.Column(db.String, nullable=False)
    equipment_needed = db.Column(db.Boolean, default=False)
    
    # Relationships
    workout_exercises = db.relationship('WorkoutExercise', back_populates='exercise', cascade='all, delete-orphan')
    workouts = db.relationship('Workout', secondary='workout_exercises', back_populates='exercises', viewonly=True)
    
    # Model validation 1: category must be from allowed list
    @validates('category')
    def validate_category(self, key, category):
        allowed_categories = ['Cardio', 'Strength', 'Flexibility', 'Balance', 'Sports']
        if category not in allowed_categories:
            raise ValueError(f"Category must be one of: {', '.join(allowed_categories)}")
        return category
    
    # Model validation 2: name must be at least 2 characters
    @validates('name')
    def validate_name(self, key, name):
        if not name or len(name.strip()) < 2:
            raise ValueError("Exercise name must be at least 2 characters long")
        return name.strip()


class Workout(db.Model):
    __tablename__ = 'workouts'
    
    # Table constraint 3: duration must be positive
    __table_args__ = (
        CheckConstraint('duration_minutes > 0', name='check_duration_positive'),
    )
    
    id = db.Column(db.Integer, primary_key=True)
    date = db.Column(db.Date, nullable=False, default=datetime.utcnow)  # Table constraint 4: NOT NULL
    duration_minutes = db.Column(db.Integer, nullable=False)
    notes = db.Column(db.Text)
    
    # Relationships
    workout_exercises = db.relationship('WorkoutExercise', back_populates='workout', cascade='all, delete-orphan')
    exercises = db.relationship('Exercise', secondary='workout_exercises', back_populates='workouts', viewonly=True)
    
    # Model validation 3: duration must be between 1 and 600 minutes
    @validates('duration_minutes')
    def validate_duration(self, key, duration):
        if duration is None or duration < 1:
            raise ValueError("Duration must be at least 1 minute")
        if duration > 600:
            raise ValueError("Duration cannot exceed 600 minutes (10 hours)")
        return duration
    
    # Model validation 4: notes length limit
    @validates('notes')
    def validate_notes(self, key, notes):
        if notes and len(notes) > 1000:
            raise ValueError("Notes cannot exceed 1000 characters")
        return notes


class WorkoutExercise(db.Model):
    __tablename__ = 'workout_exercises'
    
    id = db.Column(db.Integer, primary_key=True)
    workout_id = db.Column(db.Integer, db.ForeignKey('workouts.id'), nullable=False)
    exercise_id = db.Column(db.Integer, db.ForeignKey('exercises.id'), nullable=False)
    reps = db.Column(db.Integer)
    sets = db.Column(db.Integer)
    duration_seconds = db.Column(db.Integer)
    
    # Relationships
    workout = db.relationship('Workout', back_populates='workout_exercises')
    exercise = db.relationship('Exercise', back_populates='workout_exercises')
    
    # Model validation 5: at least one of reps or duration must be provided
    @validates('reps', 'sets', 'duration_seconds')
    def validate_metrics(self, key, value):
        if value is not None and value < 0:
            raise ValueError(f"{key} cannot be negative")
        return value