import os
from flask import Flask, render_template, request, flash, redirect, url_for
from pymongo import MongoClient
from dotenv import load_dotenv
from models import User, CATEGORIES

load_dotenv()
app = Flask(__name__)
app.secret_key = os.getenv('SECRET_KEY', 'development-only-change-me')
app.config['MAX_CONTENT_LENGTH'] = 16 * 1024

def parse_user(form):
    try:
        age = int(form.get('age', ''))
        income = float(form.get('total_income', ''))
        if not __import__('math').isfinite(income):
            raise ValueError()
        expenses = {}
        for category in CATEGORIES:
            selected = form.get(f'check_{category}') == 'on'
            raw = form.get(f'amount_{category}', '').strip()
            if selected and not raw:
                raise ValueError(f'Enter an amount for {category.replace("_", " ")}.')
            amount = float(raw) if selected else 0.0
            if not __import__('math').isfinite(amount):
                raise ValueError()
            expenses[category] = amount
        return User(age=age, gender=form.get('gender', ''), total_income=income, expenses=expenses)
    except (TypeError, ValueError) as exc:
        raise ValueError(str(exc) if str(exc) else 'Enter valid numeric values.') from exc

@app.get('/')
def index():
    return render_template('index.html', categories=CATEGORIES)

@app.post('/submit')
def submit():
    try:
        user = parse_user(request.form)
        with MongoClient(os.environ['MONGO_URI'], serverSelectionTimeoutMS=4000) as client:
            client[os.getenv('MONGO_DB', 'health_survey')]['participants'].insert_one(user.to_document())
        flash('Thank you. Your response was recorded.', 'success')
        return redirect(url_for('index'))
    except (ValueError, KeyError) as exc:
        flash(f'Please correct your response: {exc}', 'error')
    except Exception:
        app.logger.exception('Database write failed')
        flash('Unable to save your response right now. Please try again later.', 'error')
    return render_template('index.html', categories=CATEGORIES), 400

@app.get('/health')
def health():
    return {'status': 'ok'}

if __name__ == '__main__':
    app.run(debug=os.getenv('FLASK_DEBUG') == '1')
