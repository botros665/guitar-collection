from flask import Flask, render_template, request, redirect, url_for, flash
from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'your-secret-key-here'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///guitars.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

class Guitar(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    manufacturer = db.Column(db.String(100), nullable=False)
    model = db.Column(db.String(100), nullable=False)
    number_of_strings = db.Column(db.Integer, nullable=False)
    guitar_type = db.Column(db.String(20), nullable=False)  # 'electric' or 'acoustic'
    year_made = db.Column(db.Integer)
    color = db.Column(db.String(50))
    description = db.Column(db.Text)
    date_added = db.Column(db.DateTime, default=datetime.utcnow)
    
    def __repr__(self):
        return f'<Guitar {self.manufacturer} {self.model}>'

@app.route('/')
def index():
    guitars = Guitar.query.order_by(Guitar.date_added.desc()).all()
    return render_template('index.html', guitars=guitars)

@app.route('/add', methods=['GET', 'POST'])
def add_guitar():
    if request.method == 'POST':
        manufacturer = request.form['manufacturer']
        model = request.form['model']
        number_of_strings = request.form['number_of_strings']
        guitar_type = request.form['guitar_type']
        year_made = request.form.get('year_made')
        color = request.form.get('color')
        description = request.form.get('description')
        
        if not manufacturer or not model or not number_of_strings or not guitar_type:
            flash('Please fill in all required fields', 'error')
            return redirect(url_for('add_guitar'))
        
        guitar = Guitar(
            manufacturer=manufacturer,
            model=model,
            number_of_strings=int(number_of_strings),
            guitar_type=guitar_type,
            year_made=int(year_made) if year_made else None,
            color=color,
            description=description
        )
        
        db.session.add(guitar)
        db.session.commit()
        flash('Guitar added successfully!', 'success')
        return redirect(url_for('index'))
    
    return render_template('add.html')

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_guitar(id):
    guitar = Guitar.query.get_or_404(id)
    
    if request.method == 'POST':
        guitar.manufacturer = request.form['manufacturer']
        guitar.model = request.form['model']
        guitar.number_of_strings = int(request.form['number_of_strings'])
        guitar.guitar_type = request.form['guitar_type']
        guitar.year_made = int(request.form['year_made']) if request.form.get('year_made') else None
        guitar.color = request.form.get('color')
        guitar.description = request.form.get('description')
        
        db.session.commit()
        flash('Guitar updated successfully!', 'success')
        return redirect(url_for('index'))
    
    return render_template('edit.html', guitar=guitar)

@app.route('/delete/<int:id>', methods=['POST'])
def delete_guitar(id):
    guitar = Guitar.query.get_or_404(id)
    db.session.delete(guitar)
    db.session.commit()
    flash('Guitar deleted successfully!', 'success')
    return redirect(url_for('index'))

@app.route('/view/<int:id>')
def view_guitar(id):
    guitar = Guitar.query.get_or_404(id)
    return render_template('view.html', guitar=guitar)

@app.route('/report/manufacturers')
def manufacturer_report():
    guitars = Guitar.query.order_by(Guitar.manufacturer, Guitar.model).all()
    manufacturers = {}
    for guitar in guitars:
        if guitar.manufacturer not in manufacturers:
            manufacturers[guitar.manufacturer] = []
        manufacturers[guitar.manufacturer].append(guitar)
    return render_template('manufacturer_report.html', manufacturers=manufacturers)

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
