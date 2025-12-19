# Workout Tracker API

A Flask-based REST API for tracking workouts and exercises with comprehensive validation and relationship management.

## Description

This application provides a robust backend API for managing workout routines. Users can create and track exercises, build workouts, and associate exercises with workouts while capturing important metrics like reps, sets, and duration. The API includes multi-layer validation (database constraints, model validations, and schema validations) to ensure data integrity.

**Key Features:**
- Complete CRUD operations for workouts and exercises
- Many-to-many relationship between workouts and exercises
- Track exercise metrics (reps, sets, duration) for each workout
- Marshmallow schemas for data serialization/deserialization
- Cascade delete functionality
- Comprehensive validation at database, model, and schema levels

## Installation

1. **Clone the repository**
   ```bash
   git clone <your-repo-url>
   cd WorkoutApplicationSummativeLab
   ```

2. **Install dependencies using Pipenv**
   ```bash
   pipenv install
   ```

3. **Activate the virtual environment**
   ```bash
   pipenv shell
   ```

4. **Initialize the database**
   ```bash
   flask db init
   flask db migrate -m 'Initial migration'
   flask db upgrade head
   ```

5. **Seed the database with sample data**
   ```bash
   python seed.py
   ```

## Run Instructions

**Start the Flask development server:**
```bash
flask run
```

The API will be available at `http://localhost:5555`

**Test the API using curl or Postman:**
- `GET /workouts` - List all workouts
- `GET /workouts/<id>` - View specific workout with exercises
- `POST /workouts` - Create a new workout
- `DELETE /workouts/<id>` - Delete a workout
- `GET /exercises` - List all exercises
- `GET /exercises/<id>` - View specific exercise
- `POST /exercises` - Create a new exercise
- `DELETE /exercises/<id>` - Delete an exercise
- `POST /workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` - Add exercise to workout