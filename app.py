from flask import Flask, render_template, request, redirect, url_for, flash, session
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'smart-solar-super-secret-key'

# --- DATABASE CONFIGURATION ---
# Replace 'root' and 'your_password' with your actual MySQL username and password.
# Make sure the database 'smart_solar_advisor' is already created in MySQL.
app.config['SQLALCHEMY_DATABASE_URI'] = 'mysql+pymysql://root:ajutur%235%232007%40@localhost/smart_solar_advisor'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# --- DATABASE MODELS (Mapped to your MySQL Schema) ---

class User(db.Model):
    __tablename__ = 'users'
    user_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    full_name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(150), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    phone = db.Column(db.String(15))
    city = db.Column(db.String(100))
    state = db.Column(db.String(100))
    electricity_provider = db.Column(db.String(100)) # New field
    total_points = db.Column(db.Integer, default=0)  # New field for gamification
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    # Relationships
    usages = db.relationship('ElectricityUsage', backref='user', lazy=True, cascade="all, delete")
    systems = db.relationship('SolarSystem', backref='user', lazy=True, cascade="all, delete")

class Location(db.Model):
    __tablename__ = 'locations'
    location_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    city = db.Column(db.String(100))
    state = db.Column(db.String(100))
    latitude = db.Column(db.Numeric(10, 6))
    longitude = db.Column(db.Numeric(10, 6))
    avg_sun_hours = db.Column(db.Numeric(4, 2))
    
    usages = db.relationship('ElectricityUsage', backref='location', lazy=True)

class ElectricityUsage(db.Model):
    __tablename__ = 'electricity_usage'
    usage_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'))
    location_id = db.Column(db.Integer, db.ForeignKey('locations.location_id'))
    monthly_units = db.Column(db.Integer)
    monthly_bill = db.Column(db.Numeric(10, 2))
    roof_area = db.Column(db.Numeric(10, 2))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class SolarSystem(db.Model):
    __tablename__ = 'solar_systems'
    system_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.user_id', ondelete='CASCADE'))
    system_capacity_kw = db.Column(db.Numeric(5, 2))
    installation_year = db.Column(db.Integer)
    panel_type = db.Column(db.String(50))
    generation_meter_id = db.Column(db.String(50))
    grid_meter_id = db.Column(db.String(50))
    roof_area_used = db.Column(db.Numeric(10, 2))
    # Relationships
    generations = db.relationship('SolarGeneration', backref='system', lazy=True, cascade="all, delete")
    costs = db.relationship('InstallationCost', backref='system', lazy=True, cascade="all, delete")
    finances = db.relationship('FinancialAnalysis', backref='system', lazy=True, cascade="all, delete")
    impacts = db.relationship('EnvironmentalImpact', backref='system', lazy=True, cascade="all, delete")

class SolarGeneration(db.Model):
    __tablename__ = 'solar_generation'
    generation_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    system_id = db.Column(db.Integer, db.ForeignKey('solar_systems.system_id', ondelete='CASCADE'))
    daily_generation_kwh = db.Column(db.Numeric(10, 2))
    monthly_generation_kwh = db.Column(db.Numeric(10, 2))
    yearly_generation_kwh = db.Column(db.Numeric(10, 2))
    performance_ratio = db.Column(db.Numeric(4, 2))

class InstallationCost(db.Model):
    __tablename__ = 'installation_costs'
    cost_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    system_id = db.Column(db.Integer, db.ForeignKey('solar_systems.system_id', ondelete='CASCADE'))
    cost_per_kw = db.Column(db.Numeric(10, 2))
    total_installation_cost = db.Column(db.Numeric(10, 2))
    subsidy_amount = db.Column(db.Numeric(10, 2))
    final_cost = db.Column(db.Numeric(10, 2))

class FinancialAnalysis(db.Model):
    __tablename__ = 'financial_analysis'
    finance_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    system_id = db.Column(db.Integer, db.ForeignKey('solar_systems.system_id', ondelete='CASCADE'))
    monthly_savings = db.Column(db.Numeric(10, 2))
    yearly_savings = db.Column(db.Numeric(10, 2))
    break_even_years = db.Column(db.Numeric(5, 2))
    lifetime_savings = db.Column(db.Numeric(12, 2))

class EnvironmentalImpact(db.Model):
    __tablename__ = 'environmental_impact'
    impact_id = db.Column(db.Integer, primary_key=True, autoincrement=True)
    system_id = db.Column(db.Integer, db.ForeignKey('solar_systems.system_id', ondelete='CASCADE'))
    co2_reduction_tons = db.Column(db.Numeric(10, 2))
    trees_equivalent = db.Column(db.Integer)

# Create tables if they don't exist
with app.app_context():
    db.create_all()


# --- ROUTES ---

@app.route('/')
@app.route('/index.html')
def index():
    return render_template('index.html')

@app.route('/dashboard')
@app.route('/dashboard.html')
def dashboard():
    # 1. Secure the route: Check if user is logged in
    if 'user_id' not in session:
        flash('Please log in to view your dashboard.', 'danger')
        return redirect(url_for('login'))
    
    # 2. Fetch the logged-in user's data from MySQL
    current_user = db.session.get(User, session['user_id'])
    
    # Safety check: if user session exists but user is not in DB
    if not current_user:
        session.pop('user_id', None)
        return redirect(url_for('login'))
    
    # 3. Setup default chart/widget data 
    dashboard_data = {
        'today_generation': 28.4,
        'grid_consumption': 4.2,
        'exported_grid': 12.1,
        'monthly_savings': 142.50,
        'chart_labels': ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
        'chart_generation': [22, 28, 25, 30, 24, 32, 28.4],
        'chart_consumption': [12, 10, 14, 8, 11, 6, 4.2]
    }

    # 4. Send the user and data to the HTML page
    return render_template('dashboard.html', user=current_user, data=dashboard_data)

@app.route('/analytics')
@app.route('/analytics.html')
def analytics():
    return render_template('analytics.html')

@app.route('/calculator')
@app.route('/calculator.html')
def calculator():
    return render_template('calculator.html')

@app.route('/gamification')
@app.route('/gamification.html')
def gamification():
    return render_template('gamification.html')

@app.route('/leaderboard')
@app.route('/leaderboard.html')
def leaderboard():
    return render_template('leaderboard.html')

@app.route('/profile')
@app.route('/profile.html')
def profile():
    return render_template('profile.html')

@app.route('/subsidy')
@app.route('/subsidy.html')
def subsidy():
    return render_template('subsidy.html')

@app.route('/impact')
@app.route('/impact.html')
def impact():
    return render_template('impact.html')

# --- AUTHENTICATION & ONBOARDING ROUTES ---

@app.route('/login', methods=['GET', 'POST'])
@app.route('/login.html', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        password = request.form.get('password')
        
        user = User.query.filter_by(email=email).first()
        if user and check_password_hash(user.password_hash, password):
            session['user_id'] = user.user_id
            flash('Login successful!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Invalid email or password', 'danger')
            
    return render_template('login.html')

@app.route('/register-type')
@app.route('/register-type.html')
def register_type():
    return render_template('register-type.html')

@app.route('/register-install', methods=['GET', 'POST'])
@app.route('/register-install.html', methods=['GET', 'POST'])
def register_install():
    if request.method == 'POST':
        # 1. Capture form data from the HTML
        name = request.form.get('full_name')
        email = request.form.get('email')
        provider = request.form.get('electricity_provider') 
        
        # 2. Securely hash the password
        hashed_pw = generate_password_hash("password123", method='pbkdf2:sha256')
        
        # 3. Create the new user object (matching your new SQL schema)
        new_user = User(
            full_name=name, 
            email=email, 
            electricity_provider=provider, 
            password_hash=hashed_pw
        )
        
        # 4. Save to MySQL
        try:
            db.session.add(new_user)
            db.session.commit()
            flash('Registration successful!', 'success')
            return redirect(url_for('calculator'))
        except Exception as e:
            db.session.rollback()
            flash(f'Error saving to database: {str(e)}', 'danger')
            
    return render_template('register-install.html')

@app.route('/register-solar', methods=['GET', 'POST'])
@app.route('/register-solar.html', methods=['GET', 'POST'])
def register_solar():
    if request.method == 'POST':
        # 1. Capture User data
        name = request.form.get('full_name')
        email = request.form.get('email')
        city = request.form.get('city')
        
        # 2. Capture Solar System data
        system_size = request.form.get('system_size')
        install_year = request.form.get('installation_year')
        panel_type = request.form.get('panel_type')
        gen_meter = request.form.get('generation_meter_id')
        grid_meter = request.form.get('grid_meter_id')
        
        # Placeholder password setup
        hashed_pw = generate_password_hash("password123", method='pbkdf2:sha256')
        
        try:
            # 3. Create the User (Only passing User columns!)
            new_user = User(
                full_name=name, 
                email=email, 
                city=city, 
                password_hash=hashed_pw
            )
            db.session.add(new_user)
            db.session.flush() # This generates the user_id without finalizing the save yet
            
            # 4. Create the Solar System linked to the new user
            new_system = SolarSystem(
                user_id=new_user.user_id,
                system_capacity_kw=system_size,
                installation_year=install_year,
                panel_type=panel_type,
                generation_meter_id=gen_meter,
                grid_meter_id=grid_meter
            )
            db.session.add(new_system)
            
            # 5. Finalize the save for BOTH tables
            db.session.commit()
            
            # 6. Automatically log the user in so the Dashboard has data to show
            session['user_id'] = new_user.user_id
            
            return redirect(url_for('dashboard'))
            
        except Exception as e:
            db.session.rollback()
            flash(f'Database Error: {str(e)}', 'danger')
            
    return render_template('register-solar.html')


if __name__ == '__main__':
    app.run(debug=True, port=5000)