from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime, date, timedelta
from database import init_db, get_db_connection

app = Flask(__name__)
app.secret_key = 'super_secret_gym_key'

# Initialize database on startup
with app.app_context():
    init_db()

def update_expired_packages():
    """Automatically updates status of packages that have passed their end_date"""
    conn = get_db_connection()
    today = date.today().strftime('%Y-%m-%d')
    conn.execute('''
        UPDATE member_packages
        SET status = 'Expired'
        WHERE end_date < ? AND status = 'Active'
    ''', (today,))
    conn.commit()
    conn.close()

@app.before_request
def before_request():
    update_expired_packages()

# ==================== DASHBOARD ====================

@app.route('/')
def dashboard():
    conn = get_db_connection()
    
    # Key metrics
    total_members = conn.execute('SELECT COUNT(*) FROM members').fetchone()[0]
    total_trainers = conn.execute('SELECT COUNT(*) FROM trainers').fetchone()[0]
    active_memberships = conn.execute("SELECT COUNT(*) FROM member_packages WHERE status = 'Active'").fetchone()[0]
    expired_memberships = conn.execute("SELECT COUNT(*) FROM member_packages WHERE status = 'Expired'").fetchone()[0]
    
    revenue_row = conn.execute('SELECT SUM(amount) FROM payments').fetchone()
    total_revenue = revenue_row[0] if revenue_row[0] else 0.0

    # Notification Logic: Expiring soon (within 7 days) or already expired recently
    today = date.today()
    next_week = today + timedelta(days=7)
    today_str = today.strftime('%Y-%m-%d')
    next_week_str = next_week.strftime('%Y-%m-%d')
    
    notifications_query = '''
        SELECT m.id as member_id, m.name, mp.end_date, mp.status, p.package_name
        FROM member_packages mp
        JOIN members m ON mp.member_id = m.id
        JOIN packages p ON mp.package_id = p.id
        WHERE mp.end_date <= ? AND mp.status = 'Active' 
           OR mp.status = 'Expired'
        ORDER BY mp.end_date DESC
    '''
    # Wait, the prompt says: "end_date in member_packages is less than or equal to today (expired) or between today and the next 7 days (expiring soon)"
    # We can fetch expiring in 7 days:
    alerts_query = '''
        SELECT m.id as member_id, m.name, mp.end_date, mp.status, p.package_name,
               CASE 
                   WHEN mp.end_date < ? THEN 'Expired'
                   ELSE 'Expiring Soon'
               END as alert_type
        FROM member_packages mp
        JOIN members m ON mp.member_id = m.id
        JOIN packages p ON mp.package_id = p.id
        WHERE mp.end_date <= ?
        ORDER BY mp.end_date ASC
    '''
    alerts = conn.execute(alerts_query, (today_str, next_week_str)).fetchall()
    
    conn.close()
    return render_template('dashboard.html', 
                           total_members=total_members,
                           total_trainers=total_trainers,
                           active_memberships=active_memberships,
                           expired_memberships=expired_memberships,
                           total_revenue=total_revenue,
                           alerts=alerts,
                           today=today_str)

# ==================== MEMBERS ====================

@app.route('/members')
def members():
    conn = get_db_connection()
    members_list = conn.execute('SELECT * FROM members ORDER BY id DESC').fetchall()
    conn.close()
    return render_template('members.html', members=members_list)

@app.route('/members/add', methods=('POST',))
def add_member():
    name = request.form['name']
    phone = request.form['phone']
    email = request.form['email']
    address = request.form['address']
    age = request.form['age']
    gender = request.form['gender']
    join_date = date.today().strftime('%Y-%m-%d')

    conn = get_db_connection()
    conn.execute('''
        INSERT INTO members (name, phone, email, address, age, gender, join_date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', (name, phone, email, address, age, gender, join_date))
    conn.commit()
    conn.close()
    flash('Member added successfully!', 'success')
    return redirect(url_for('members'))

@app.route('/members/edit/<int:id>', methods=('POST',))
def edit_member(id):
    name = request.form['name']
    phone = request.form['phone']
    email = request.form['email']
    address = request.form['address']
    age = request.form['age']
    gender = request.form['gender']

    conn = get_db_connection()
    conn.execute('''
        UPDATE members 
        SET name = ?, phone = ?, email = ?, address = ?, age = ?, gender = ?
        WHERE id = ?
    ''', (name, phone, email, address, age, gender, id))
    conn.commit()
    conn.close()
    flash('Member updated successfully!', 'success')
    return redirect(url_for('members'))

@app.route('/members/delete/<int:id>', methods=('POST',))
def delete_member(id):
    conn = get_db_connection()
    # Delete related records first to maintain integrity
    conn.execute('DELETE FROM payments WHERE member_id = ?', (id,))
    conn.execute('DELETE FROM member_packages WHERE member_id = ?', (id,))
    conn.execute('DELETE FROM members WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Member deleted successfully!', 'danger')
    return redirect(url_for('members'))

@app.route('/members/<int:id>')
def member_detail(id):
    conn = get_db_connection()
    member = conn.execute('SELECT * FROM members WHERE id = ?', (id,)).fetchone()
    
    # JOIN query as requested
    history_query = '''
        SELECT mp.id, p.package_name, mp.start_date, mp.end_date, mp.amount_paid, mp.status, pay.payment_mode
        FROM member_packages mp
        JOIN packages p ON mp.package_id = p.id
        LEFT JOIN payments pay ON pay.member_id = mp.member_id AND pay.package_id = mp.package_id AND pay.payment_date = mp.start_date
        WHERE mp.member_id = ?
        ORDER BY mp.start_date DESC
    '''
    history = conn.execute(history_query, (id,)).fetchall()
    conn.close()
    
    if member is None:
        flash('Member not found', 'danger')
        return redirect(url_for('members'))
        
    return render_template('member_detail.html', member=member, history=history)

# ==================== TRAINERS ====================

@app.route('/trainers')
def trainers():
    conn = get_db_connection()
    trainers_list = conn.execute('SELECT * FROM trainers').fetchall()
    conn.close()
    return render_template('trainers.html', trainers=trainers_list)

@app.route('/trainers/add', methods=('POST',))
def add_trainer():
    name = request.form['name']
    phone = request.form['phone']
    email = request.form['email']
    specialization = request.form['specialization']
    experience = request.form['experience_years']
    salary = request.form['salary']

    conn = get_db_connection()
    conn.execute('''
        INSERT INTO trainers (name, phone, email, specialization, experience_years, salary)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', (name, phone, email, specialization, experience, salary))
    conn.commit()
    conn.close()
    flash('Trainer added successfully!', 'success')
    return redirect(url_for('trainers'))

@app.route('/trainers/edit/<int:id>', methods=('POST',))
def edit_trainer(id):
    name = request.form['name']
    phone = request.form['phone']
    email = request.form['email']
    specialization = request.form['specialization']
    experience = request.form['experience_years']
    salary = request.form['salary']

    conn = get_db_connection()
    conn.execute('''
        UPDATE trainers 
        SET name = ?, phone = ?, email = ?, specialization = ?, experience_years = ?, salary = ?
        WHERE id = ?
    ''', (name, phone, email, specialization, experience, salary, id))
    conn.commit()
    conn.close()
    flash('Trainer updated successfully!', 'success')
    return redirect(url_for('trainers'))

@app.route('/trainers/delete/<int:id>', methods=('POST',))
def delete_trainer(id):
    conn = get_db_connection()
    conn.execute('DELETE FROM trainers WHERE id = ?', (id,))
    conn.commit()
    conn.close()
    flash('Trainer deleted successfully!', 'danger')
    return redirect(url_for('trainers'))

# ==================== PACKAGES ====================

@app.route('/packages')
def packages():
    conn = get_db_connection()
    packages_list = conn.execute('SELECT * FROM packages').fetchall()
    conn.close()
    return render_template('packages.html', packages=packages_list)

@app.route('/packages/add', methods=('POST',))
def add_package():
    name = request.form['package_name']
    duration = request.form['duration_days']
    price = request.form['price']

    conn = get_db_connection()
    conn.execute('''
        INSERT INTO packages (package_name, duration_days, price)
        VALUES (?, ?, ?)
    ''', (name, duration, price))
    conn.commit()
    conn.close()
    flash('Package added successfully!', 'success')
    return redirect(url_for('packages'))

@app.route('/packages/edit/<int:id>', methods=('POST',))
def edit_package(id):
    name = request.form['package_name']
    duration = request.form['duration_days']
    price = request.form['price']

    conn = get_db_connection()
    conn.execute('''
        UPDATE packages 
        SET package_name = ?, duration_days = ?, price = ?
        WHERE id = ?
    ''', (name, duration, price, id))
    conn.commit()
    conn.close()
    flash('Package updated successfully!', 'success')
    return redirect(url_for('packages'))

# ==================== RENEWAL ====================

@app.route('/renewal', methods=('GET', 'POST'))
def renewal():
    conn = get_db_connection()
    
    if request.method == 'POST':
        member_id = request.form['member_id']
        package_id = request.form['package_id']
        payment_mode = request.form['payment_mode']
        
        # Get package details
        package = conn.execute('SELECT * FROM packages WHERE id = ?', (package_id,)).fetchone()
        
        start_date = date.today()
        end_date = start_date + timedelta(days=package['duration_days'])
        amount = package['price']
        
        start_date_str = start_date.strftime('%Y-%m-%d')
        end_date_str = end_date.strftime('%Y-%m-%d')
        
        # Insert into member_packages
        conn.execute('''
            INSERT INTO member_packages (member_id, package_id, start_date, end_date, amount_paid, status)
            VALUES (?, ?, ?, ?, ?, ?)
        ''', (member_id, package_id, start_date_str, end_date_str, amount, 'Active'))
        
        # Insert into payments
        conn.execute('''
            INSERT INTO payments (member_id, package_id, amount, payment_date, payment_mode)
            VALUES (?, ?, ?, ?, ?)
        ''', (member_id, package_id, amount, start_date_str, payment_mode))
        
        conn.commit()
        conn.close()
        flash('Membership renewed successfully!', 'success')
        return redirect(url_for('member_detail', id=member_id))
        
    # GET request
    members = conn.execute('SELECT id, name, phone FROM members ORDER BY name').fetchall()
    packages = conn.execute('SELECT * FROM packages').fetchall()
    
    # Select specific member if passed in query string
    selected_member_id = request.args.get('member_id', type=int)
    
    conn.close()
    return render_template('renewal.html', members=members, packages=packages, selected_member_id=selected_member_id)

if __name__ == '__main__':
    app.run(debug=True)
