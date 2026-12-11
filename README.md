# Workout Application Backend

## Description

This project is a REST API built with Python and Flask. It allows users to manage workouts and exercises.

Users can create, view and delete workouts and exercises. They can also add exercises to workouts and record the number of sets, repetitions and exercise duration.

The application uses SQLite to store data.

## Technologies Used

- Python
- Flask
- Flask-SQLAlchemy
- Flask-Migrate
- SQLAlchemy
- Marshmallow
- SQLite
- Pipenv

## Project Structure

```text
flask-sqlalchemy-workout-application-backend/
│
├── migrations/
├── server/
│   ├── app.py
│   ├── models.py
│   ├── schemas.py
│   └── seed.py
│
├── .gitignore
├── Pipfile
├── Pipfile.lock
└── README.md
```

## Database Models

The application has three database tables:

**Exercise**
- id
- name
- category
- equipment_needed

**Workout**
- id
- date
- duration_minutes
- notes

**WorkoutExercise**

This table connects workouts and exercises. It also stores:
- id
- workout_id
- exercise_id
- sets
- reps
- duration_seconds

A workout can contain multiple exercises, and an exercise can belong to multiple workouts.

## Installation and Setup

### 1. Clone the repository

```bash
git clone <repository-url>
```

Navigate into the project folder:

```bash
cd flask-sqlalchemy-workout-application-backend
```

### 2. Install Pipenv

If Pipenv is not installed:

```bash
py -m pip install pipenv
```

### 3. Install dependencies

```bash
py -m pipenv install
```

### 4. Set up the database

Run the database migrations:

```bash
py -m pipenv run flask --app server/app.py db upgrade
```

### 5. Add sample data

Run the seed file:

```bash
py -m pipenv run python server/seed.py
```

This adds sample workouts and exercises to the database.

**Note:** The seed script deletes existing database records before adding the sample data.

### 6. Start the application

```bash
py -m pipenv run flask --app server/app.py run --port 5555
```

The application runs at:

`http://127.0.0.1:5555`

Keep the terminal running while using the API.

## API Endpoints

### Workouts

| Method | Endpoint | Description |
|---|---|---|
| GET | `/workouts` | Get all workouts |
| GET | `/workouts/<id>` | Get one workout |
| POST | `/workouts` | Create a workout |
| DELETE | `/workouts/<id>` | Delete a workout |

### Exercises

| Method | Endpoint | Description |
|---|---|---|
| GET | `/exercises` | Get all exercises |
| GET | `/exercises/<id>` | Get one exercise |
| POST | `/exercises` | Create an exercise |
| DELETE | `/exercises/<id>` | Delete an exercise |

### Workout Exercises

| Method | Endpoint | Description |
|---|---|---|
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout |

## Example Requests

### Create a workout

**POST** `/workouts`

```json
{
    "date": "2026-12-12",
    "duration_minutes": 45,
    "notes": "Upper body day"
}
```

### Create an exercise

**POST** `/exercises`

```json
{
    "name": "Squats",
    "category": "Legs",
    "equipment_needed": false
}
```

### Add an exercise to a workout

**POST** `/workouts/1/exercises/1/workout_exercises`

```json
{
    "sets": 3,
    "reps": 12
}
```

## Validation

Marshmallow schemas are used to validate incoming data.

The application checks that:

- Exercise names are not empty.
- Required fields are provided.
- Workout duration is greater than zero.
- Sets, repetitions and exercise duration are positive when provided.

Invalid data returns validation error messages.

## Testing

The API can be tested using a web browser or curl in the terminal.

Example:

```bash
curl http://127.0.0.1:5555/workouts
```

## Author

Developed as a Flask and SQLAlchemy backend project.