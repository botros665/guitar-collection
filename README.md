# Guitar Collection Web Application

A Python Flask web application for managing a personal guitar collection with a SQLite database backend.

## Features

- **View Collection**: Display all guitars in your collection with details
- **Add Guitars**: Add new guitars to your collection
- **Edit Guitars**: Update existing guitar information
- **Delete Guitars**: Remove guitars from your collection
- **Search & Filter**: View individual guitar details
- **Responsive Design**: Works on desktop and mobile devices

## Guitar Information Tracked

- Manufacturer (required)
- Model (required)
- Number of strings (required) - 4, 6, 7, 8, or 12
- Type (required) - Electric or Acoustic
- Year made (optional)
- Color (optional)
- Description (optional)

## Installation

1. Clone or download this project
2. Navigate to the project directory
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Running the Application

1. Make sure you're in the `guitar_collection` directory
2. Run the application:
   ```bash
   python app.py
   ```
3. Open your web browser and go to `http://127.0.0.1:5000`

## Database

The application uses SQLite database (`guitars.db`) which will be automatically created when you first run the application. No additional database setup is required.

## Project Structure

```
guitar_collection/
├── app.py                 # Main Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── guitars.db            # SQLite database (created automatically)
├── templates/            # HTML templates
│   ├── base.html         # Base template with navigation
│   ├── index.html        # Home page - list all guitars
│   ├── add.html          # Add new guitar form
│   ├── edit.html         # Edit existing guitar
│   └── view.html         # View guitar details
└── static/
    └── css/
        └── style.css     # Custom CSS styling
```

## Usage

1. **Add Your First Guitar**: Click "Add New Guitar" on the home page
2. **View Collection**: All guitars are displayed on the home page in card format
3. **Edit Guitar**: Click "Edit" on any guitar card to modify its details
4. **View Details**: Click "View" to see full information about a guitar
5. **Delete Guitar**: Click "Delete" to remove a guitar (with confirmation)

## Technologies Used

- **Backend**: Python 3, Flask, SQLAlchemy
- **Database**: SQLite
- **Frontend**: HTML5, Bootstrap 5, CSS3
- **Icons**: Font Awesome (via Bootstrap)
