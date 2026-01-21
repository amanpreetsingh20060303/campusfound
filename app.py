import os
from flask import Flask, render_template, request, redirect, url_for, flash
from werkzeug.utils import secure_filename
from flask_login import LoginManager, login_user, logout_user, login_required, current_user
from config import Config
from models import db, Item, Claim, User

app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
db.init_app(app)
login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

# Ensure upload directory exists
os.makedirs(app.config['UPLOAD_FOLDER'], exist_ok=True)

ALLOWED_EXTENSIONS = {'png', 'jpg', 'jpeg', 'gif'}

def allowed_file(filename):
    return '.' in filename and \
           filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS

# Database creation logic moved to startup

@app.route('/login', methods=['GET', 'POST'])
def login():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
        
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        user = User.query.filter_by(username=username).first()
        
        if user and user.check_password(password):
            login_user(user)
            flash('Logged in successfully.', 'success')
            next_page = request.args.get('next')
            return redirect(next_page or url_for('home'))
        else:
            flash('Invalid username or password.', 'error')
            
    return render_template('login.html')

@app.route('/signup', methods=['GET', 'POST'])
def signup():
    if current_user.is_authenticated:
        return redirect(url_for('home'))
        
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        if User.query.filter_by(username=username).first():
            flash('Username already exists.', 'error')
        else:
            new_user = User(username=username)
            new_user.set_password(password)
            db.session.add(new_user)
            db.session.commit()
            login_user(new_user)
            flash('Account created successfully!', 'success')
            return redirect(url_for('home'))
            
    return render_template('signup.html')

@app.route('/logout')
def logout():
    logout_user()
    flash('You have been logged out.', 'success')
    return redirect(url_for('login'))

@app.route('/')
def home():
    items = Item.query.filter_by(status='lost').order_by(Item.date_reported.desc()).all()
    return render_template('home.html', items=items)

@app.route('/report', methods=['GET', 'POST'])
@login_required
def report_item():
    if request.method == 'POST':
        title = request.form.get('title')
        description = request.form.get('description')
        location = request.form.get('location')
        file = request.files.get('image')
        
        if not title or not description or not location:
            flash('Please fill in all fields', 'error')
            return redirect(request.url)
            
        filename = None
        if file and file.filename != '' and allowed_file(file.filename):
            import uuid
            ext = secure_filename(file.filename).rsplit('.', 1)[1].lower()
            filename = str(uuid.uuid4()) + '.' + ext
            file.save(os.path.join(app.config['UPLOAD_FOLDER'], filename))
            
        new_item = Item(title=title, description=description, location_found=location, image_filename=filename)
        db.session.add(new_item)
        db.session.commit()
        flash('Item reported successfully!', 'success')
        return redirect(url_for('home'))
        
    return render_template('report.html')

@app.route('/item/<int:item_id>', methods=['GET'])
def item_detail(item_id):
    item = Item.query.get_or_404(item_id)
    return render_template('item_detail.html', item=item)

@app.route('/claim/<int:item_id>', methods=['POST'])
def claim_item(item_id):
    item = Item.query.get_or_404(item_id)
    name = request.form.get('name')
    contact = request.form.get('contact')
    proof = request.form.get('proof')
    
    if not name or not contact or not proof:
        flash('Please provide all details to claim', 'error')
        return redirect(url_for('item_detail', item_id=item_id))
        
    new_claim = Claim(item_id=item.id, claimant_name=name, claimant_contact=contact, proof_description=proof)
    db.session.add(new_claim)
    db.session.commit()
    
    flash('Claim submitted for review!', 'success')
    return redirect(url_for('home'))

if __name__ == '__main__':
    # Auto-create database if not exists
    try:
        from sqlalchemy.engine.url import make_url
        import pymysql
        
        uri = app.config['SQLALCHEMY_DATABASE_URI']
        url = make_url(uri)
        
        # Connect to MySQL server (no specific DB)
        print(f"Checking database: {url.database}")
        conn = pymysql.connect(
            host=url.host,
            user=url.username,
            password=url.password,
            port=url.port or 3306
        )
        cursor = conn.cursor()
        cursor.execute(f"CREATE DATABASE IF NOT EXISTS {url.database}")
        print(f"Database '{url.database}' checked/created.")
        cursor.close()
        conn.close()
    except Exception as e:
        print(f"Database check failed (Might exist or connection error): {e}")

    # Create tables
    with app.app_context():
        db.create_all()
        print("Tables created.")

    app.run(debug=True)
