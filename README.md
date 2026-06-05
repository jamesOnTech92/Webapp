# LinkBoard

LinkBoard is a simple web application built with Flask, SQLite, and vanilla JavaScript that allows users to save, view, and delete links.

## Features
- **Add links:** Provide a title and URL to save a new link.
- **View links:** Display all saved links.
- **Delete links:** Remove unwanted links with a delete button.

## Installation

### Prerequisites
- Python 3.x installed

### Setup
1. Clone the repository:
    ```
    git clone <repository_url>
    cd <repository_directory>
    ```
2. Install the dependencies:
    ```
    pip install -r requirements.txt
    ```
3. Initialize the SQLite database:
    ```
    python3 database.py
    ```

## Running the App
1. Start the Flask server:
    ```
    python3 app.py
    ```
2. Visit `http://127.0.0.1:5000/` from your browser.

## Usage
- Use the form to add a new link by providing a title and a valid URL.
- View the links in the list displayed below the form.
- Use the delete button next to a link to remove it.

## Folder Structure
- `app.py`: Main Flask application.
- `database.py`: SQLite database initialization script.
- `requirements.txt`: Project dependencies.
- `static/index.html`: Frontend HTML with embedded JavaScript.