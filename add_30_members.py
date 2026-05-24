import sqlite3

DATABASE = 'gym.db'

def add_members():
    conn = sqlite3.connect(DATABASE)
    cursor = conn.cursor()

    members_data = [
        ('Aarav Nair', '9876543225', 'aarav.n@example.com', 'Andheri, Mumbai', 25, 'Male', '2024-04-01'),
        ('Aditi Sharma', '9876543226', 'aditi.s@example.com', 'Bandra, Mumbai', 29, 'Female', '2024-04-02'),
        ('Akhil Menon', '9876543227', 'akhil.m@example.com', 'Borivali, Mumbai', 33, 'Male', '2024-04-03'),
        ('Ananya Desai', '9876543228', 'ananya.d@example.com', 'Dadar, Mumbai', 27, 'Female', '2024-04-04'),
        ('Aniket Joshi', '9876543229', 'aniket.j@example.com', 'Thane, Mumbai', 31, 'Male', '2024-04-05'),
        ('Bhavya Verma', '9876543230', 'bhavya.v@example.com', 'Vashi, Navi Mumbai', 26, 'Female', '2024-04-06'),
        ('Chetan Kumar', '9876543231', 'chetan.k@example.com', 'Kalyan, Mumbai', 34, 'Male', '2024-04-07'),
        ('Diya Gupta', '9876543232', 'diya.g@example.com', 'Malad, Mumbai', 28, 'Female', '2024-04-08'),
        ('Esha Mehta', '9876543233', 'esha.m@example.com', 'Goregaon, Mumbai', 24, 'Female', '2024-04-09'),
        ('Gaurav Reddy', '9876543234', 'gaurav.r@example.com', 'Juhu, Mumbai', 30, 'Male', '2024-04-10'),
        ('Harish Tiwari', '9876543235', 'harish.t@example.com', 'Chembur, Mumbai', 35, 'Male', '2024-04-11'),
        ('Isha Rao', '9876543236', 'isha.rao@example.com', 'Kurla, Mumbai', 23, 'Female', '2024-04-12'),
        ('Jay Nair', '9876543237', 'jay.n@example.com', 'Powai, Mumbai', 32, 'Male', '2024-04-13'),
        ('Kavya Iyer', '9876543238', 'kavya.iyer@example.com', 'Ghatkopar, Mumbai', 29, 'Female', '2024-04-14'),
        ('Laksh Singh', '9876543239', 'laksh.s@example.com', 'Colaba, Mumbai', 27, 'Male', '2024-04-15'),
        ('Manish Patil', '9876543240', 'manish.p@example.com', 'Andheri, Mumbai', 36, 'Male', '2024-04-16'),
        ('Nandini Shah', '9876543241', 'nandini.s@example.com', 'Bandra, Mumbai', 25, 'Female', '2024-04-17'),
        ('Omkar Das', '9876543242', 'omkar.d@example.com', 'Borivali, Mumbai', 31, 'Male', '2024-04-18'),
        ('Pallavi Sen', '9876543243', 'pallavi.s@example.com', 'Dadar, Mumbai', 28, 'Female', '2024-04-19'),
        ('Qasim Khan', '9876543244', 'qasim.k@example.com', 'Thane, Mumbai', 30, 'Male', '2024-04-20'),
        ('Riddhi Kadam', '9876543245', 'riddhi.k@example.com', 'Vashi, Navi Mumbai', 26, 'Female', '2024-04-21'),
        ('Sahil Rane', '9876543246', 'sahil.r@example.com', 'Kalyan, Mumbai', 33, 'Male', '2024-04-22'),
        ('Tanvi Varma', '9876543247', 'tanvi.v@example.com', 'Malad, Mumbai', 27, 'Female', '2024-04-23'),
        ('Udit Kulkarni', '9876543248', 'udit.k@example.com', 'Goregaon, Mumbai', 29, 'Male', '2024-04-24'),
        ('Vidya Malhotra', '9876543249', 'vidya.m@example.com', 'Juhu, Mumbai', 24, 'Female', '2024-04-25'),
        ('Wahid Shaikh', '9876543250', 'wahid.s@example.com', 'Chembur, Mumbai', 34, 'Male', '2024-04-26'),
        ('Xenia Dsouza', '9876543251', 'xenia.d@example.com', 'Kurla, Mumbai', 25, 'Female', '2024-04-27'),
        ('Yash Chavan', '9876543252', 'yash.c@example.com', 'Powai, Mumbai', 31, 'Male', '2024-04-28'),
        ('Zoya Qureshi', '9876543253', 'zoya.q@example.com', 'Ghatkopar, Mumbai', 28, 'Female', '2024-04-29'),
        ('Arnav Bhatt', '9876543254', 'arnav.b@example.com', 'Colaba, Mumbai', 32, 'Male', '2024-04-30')
    ]

    cursor.executemany('''
        INSERT INTO members (name, phone, email, address, age, gender, join_date)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    ''', members_data)

    conn.commit()
    conn.close()
    print("Successfully inserted 30 more members!")

if __name__ == '__main__':
    add_members()
