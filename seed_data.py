import sqlite3

DATABASE = 'gym.db'

def seed_database():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    # Members Data
    members_data = [
        ('Rahul Sharma', '9876543210', 'rahul.s@example.com', 'Andheri, Mumbai', 28, 'Male', '2023-01-15'),
        ('Priya Singh', '9876543211', 'priya.singh@example.com', 'Bandra, Mumbai', 25, 'Female', '2023-02-20'),
        ('Amit Patel', '9876543212', 'amit.patel@example.com', 'Borivali, Mumbai', 32, 'Male', '2023-03-05'),
        ('Sneha Desai', '9876543213', 'sneha.d@example.com', 'Dadar, Mumbai', 27, 'Female', '2023-04-10'),
        ('Vikram Joshi', '9876543214', 'vikram.j@example.com', 'Thane, Mumbai', 35, 'Male', '2023-05-12'),
        ('Neha Verma', '9876543215', 'neha.v@example.com', 'Vashi, Navi Mumbai', 24, 'Female', '2023-06-18'),
        ('Rajesh Kumar', '9876543216', 'rajesh.k@example.com', 'Kalyan, Mumbai', 40, 'Male', '2023-07-22'),
        ('Pooja Gupta', '9876543217', 'pooja.g@example.com', 'Malad, Mumbai', 29, 'Female', '2023-08-05'),
        ('Rohan Mehta', '9876543218', 'rohan.m@example.com', 'Goregaon, Mumbai', 26, 'Male', '2023-09-14'),
        ('Kavita Reddy', '9876543219', 'kavita.r@example.com', 'Juhu, Mumbai', 31, 'Female', '2023-10-30'),
        ('Suresh Tiwari', '9876543220', 'suresh.t@example.com', 'Chembur, Mumbai', 38, 'Male', '2023-11-11'),
        ('Anita Rao', '9876543221', 'anita.rao@example.com', 'Kurla, Mumbai', 23, 'Female', '2023-12-01'),
        ('Manoj Nair', '9876543222', 'manoj.n@example.com', 'Powai, Mumbai', 34, 'Male', '2024-01-08'),
        ('Deepa Iyer', '9876543223', 'deepa.iyer@example.com', 'Ghatkopar, Mumbai', 28, 'Female', '2024-02-15'),
        ('Karan Singh', '9876543224', 'karan.s@example.com', 'Colaba, Mumbai', 30, 'Male', '2024-03-20')
    ]

    cursor.executemany('''
        INSERT INTO members (name, phone, email, address, age, gender, join_date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', members_data)

    # Trainers Data
    trainers_data = [
        ('Arjun Das', '9988776650', 'arjun.d@gym.com', 'Bodybuilding', 5, 30000.00),
        ('Meera Menon', '9988776651', 'meera.m@gym.com', 'Yoga & Pilates', 8, 35000.00),
        ('Kunal Shah', '9988776652', 'kunal.s@gym.com', 'CrossFit', 4, 28000.00),
        ('Riya Kapoor', '9988776653', 'riya.k@gym.com', 'Zumba', 6, 32000.00),
        ('Nitin Bajaj', '9988776654', 'nitin.b@gym.com', 'Weightlifting', 10, 45000.00),
        ('Divya Sharma', '9988776655', 'divya.s@gym.com', 'Aerobics', 7, 34000.00),
        ('Sameer Jain', '9988776656', 'sameer.j@gym.com', 'Cardio', 3, 25000.00),
        ('Anushka Sen', '9988776657', 'anushka.s@gym.com', 'Nutrition & Fitness', 9, 40000.00),
        ('Vijay Patil', '9988776658', 'vijay.p@gym.com', 'Powerlifting', 12, 50000.00),
        ('Sonia Dsouza', '9988776659', 'sonia.d@gym.com', 'Kickboxing', 5, 30000.00),
        ('Gaurav Kadam', '9988776660', 'gaurav.k@gym.com', 'General Fitness', 4, 26000.00),
        ('Preeti Rane', '9988776661', 'preeti.r@gym.com', 'Stretching & Flexibility', 6, 31000.00),
        ('Tarun Varma', '9988776662', 'tarun.v@gym.com', 'HIIT', 8, 38000.00),
        ('Smita Kulkarni', '9988776663', 'smita.k@gym.com', 'Yoga', 11, 42000.00),
        ('Varun Malhotra', '9988776664', 'varun.m@gym.com', 'Calisthenics', 7, 36000.00)
    ]

    cursor.executemany('''
        INSERT INTO trainers (name, phone, email, specialization, experience_years, salary)
        VALUES (?, ?, ?, ?, ?, ?)
    ''', trainers_data)

    conn.commit()
    conn.close()
    print("Successfully inserted 15 members and 15 trainers!")

if __name__ == '__main__':
    seed_database()
