# Sticky Notes

A small Django app for creating, viewing, editing and deleting sticky notes.

## Features
- Add a note with a title and content
- View all notes, or one note in detail
- Edit and delete notes

## Setup
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver

Then open http://127.0.0.1:8000/

## Structure
- `notes/models.py`: the Note model
- `notes/views.py`: the five CRUD views
- `notes/forms.py`: the note form
- `notes/templates/`: the HTML templates
- `notes/static/notes/styles.css`: the styling

## Checking the code style