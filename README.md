# To-do App

A beginner Flask project for making a personal to-do list.

## Features

- Create an account and log in
- Add, complete, undo, and delete tasks
- See a completion progress bar
- Save a personal note
- Store task lists separately by username while the app is running

## Run locally

1. Install Python 3.
2. Open a terminal in this project folder.
3. Install the packages:

   ```powershell
   python -m pip install -r requirements.txt
   ```

4. Start the Flask app:

   ```powershell
   python app.py
   ```

5. Open the local address printed in the terminal, usually `http://127.0.0.1:5000/`.

## Important project limits

This is currently a learning prototype. Accounts, tasks, and notes are stored in Python dictionaries in memory, so they reset when the app restarts. Use fake test accounts only. A database is needed before relying on this app for persistent data.

The Flask development server is for local testing. A public demo needs a production server and a hosting service. Phantom is a Hack Club project program, not the service that hosts the app. The `render.yaml` file describes a free Render web service and generates the session secret outside the repository. The free service can sleep while idle, and because this prototype stores data in memory, accounts and tasks can reset when it restarts. Use fake test accounts only.

