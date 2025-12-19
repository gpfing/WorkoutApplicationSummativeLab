from marshmallow import Schema, fields, validates, ValidationError, post_load
from datetime import datetime


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True)
    category = fields.Str(required=True)
    equipment_needed = fields.Bool()
    
    # Schema validation 1: name must be at least 2 characters
    @validates('name')
    def validate_name(self, value):
        if len(value.strip()) < 2:
            raise ValidationError("Exercise name must be at least 2 characters long")
    
    # Schema validation 2: category must be from allowed list
    @validates('category')
    def validate_category(self, value):
        allowed_categories = ['Cardio', 'Strength', 'Flexibility', 'Balance', 'Sports']
        if value not in allowed_categories:
            raise ValidationError(f"Category must be one of: {', '.join(allowed_categories)}")


class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int()
    exercise_id = fields.Int()
    exercise = fields.Nested(ExerciseSchema, dump_only=True)
    reps = fields.Int(allow_none=True)
    sets = fields.Int(allow_none=True)
    duration_seconds = fields.Int(allow_none=True)
    
    # Schema validation 3: reps must be positive if provided
    @validates('reps')
    def validate_reps(self, value):
        if value is not None and value <= 0:
            raise ValidationError("Reps must be a positive number")
    
    # Schema validation 4: sets must be positive if provided
    @validates('sets')
    def validate_sets(self, value):
        if value is not None and value <= 0:
            raise ValidationError("Sets must be a positive number")


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)
    duration_minutes = fields.Int(required=True)
    notes = fields.Str(allow_none=True)
    exercises = fields.List(fields.Nested(ExerciseSchema), dump_only=True)
    workout_exercises = fields.List(fields.Nested(WorkoutExerciseSchema), dump_only=True)
    
    # Schema validation 5: duration must be between 1 and 600
    @validates('duration_minutes')
    def validate_duration(self, value):
        if value < 1:
            raise ValidationError("Duration must be at least 1 minute")
        if value > 600:
            raise ValidationError("Duration cannot exceed 600 minutes")
    
    # Schema validation 6: notes cannot exceed 1000 characters
    @validates('notes')
    def validate_notes(self, value):
        if value and len(value) > 1000:
            raise ValidationError("Notes cannot exceed 1000 characters")


class WorkoutExerciseCreateSchema(Schema):
    reps = fields.Int(allow_none=True)
    sets = fields.Int(allow_none=True)
    duration_seconds = fields.Int(allow_none=True)
    
    @validates('reps')
    def validate_reps(self, value):
        if value is not None and value <= 0:
            raise ValidationError("Reps must be a positive number")
    
    @validates('sets')
    def validate_sets(self, value):
        if value is not None and value <= 0:
            raise ValidationError("Sets must be a positive number")
    
    @validates('duration_seconds')
    def validate_duration(self, value):
        if value is not None and value <= 0:
            raise ValidationError("Duration must be a positive number")


# Schema instances
exercise_schema = ExerciseSchema()
exercises_schema = ExerciseSchema(many=True)

workout_schema = WorkoutSchema()
workouts_schema = WorkoutSchema(many=True)

workout_exercise_schema = WorkoutExerciseSchema()
workout_exercises_schema = WorkoutExerciseSchema(many=True)

workout_exercise_create_schema = WorkoutExerciseCreateSchema()
