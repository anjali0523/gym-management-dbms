# ASSIGNMENT 13: PROJECT REPORT

## 1. Project Title
**Gym Management System**

## 2. Objective
The objective of this project is to design and develop a centralized Gym Management System using Python (Flask) and a relational database (SQLite). This system aims to digitize the daily operations of a fitness center, providing an intuitive interface for managing memberships, trainers, packages, and payments, while keeping track of expiring memberships.

## 3. Technology Stack
*   **Frontend:** HTML5, CSS3, Bootstrap 5 (for responsive UI/UX)
*   **Backend:** Python 3.x with Flask Framework
*   **Database:** SQLite3 (Using raw SQL queries for database interactions)
*   **Architecture:** Client-Server architecture following the MVC (Model-View-Controller) design pattern principles.

## 4. System Modules
The system comprises the following key modules:
1.  **Dashboard:** Provides a high-level overview of gym statistics, including total members, active memberships, total revenue, and real-time alerts for expiring packages.
2.  **Member Management:** Facilitates CRUD (Create, Read, Update, Delete) operations for gym members. It maintains a detailed history of each member's package subscriptions.
3.  **Trainer Management:** Allows for the administration of gym staff/trainers, tracking their specialization, experience, and salaries.
4.  **Package Management:** Enables the creation and modification of membership plans (e.g., Monthly, Quarterly, Yearly) with distinct pricing and duration configurations.
5.  **Renewal & Payments:** A dedicated module to process membership renewals, automatically linking members, packages, and payments while logging transaction details.

## 5. Database Schema (Tables)
The relational database consists of five main tables structured to ensure data integrity and normalization.

### 5.1 `members` Table
Stores personal details of gym members.
*   `id` (INTEGER, PRIMARY KEY, AUTOINCREMENT)
*   `name` (TEXT, NOT NULL)
*   `phone` (TEXT, NOT NULL)
*   `email` (TEXT)
*   `address` (TEXT)
*   `age` (INTEGER)
*   `gender` (TEXT)
*   `join_date` (DATE, NOT NULL)

### 5.2 `trainers` Table
Stores information regarding gym trainers.
*   `id` (INTEGER, PRIMARY KEY, AUTOINCREMENT)
*   `name` (TEXT, NOT NULL)
*   `phone` (TEXT, NOT NULL)
*   `email` (TEXT)
*   `specialization` (TEXT)
*   `experience_years` (INTEGER)
*   `salary` (REAL)

### 5.3 `packages` Table
Defines the various membership plans available.
*   `id` (INTEGER, PRIMARY KEY, AUTOINCREMENT)
*   `package_name` (TEXT, NOT NULL)
*   `duration_days` (INTEGER, NOT NULL)
*   `price` (REAL, NOT NULL)

### 5.4 `member_packages` Table
A mapping table that tracks which member has subscribed to which package, functioning as the membership history.
*   `id` (INTEGER, PRIMARY KEY, AUTOINCREMENT)
*   `member_id` (INTEGER, FOREIGN KEY references members.id)
*   `package_id` (INTEGER, FOREIGN KEY references packages.id)
*   `start_date` (DATE, NOT NULL)
*   `end_date` (DATE, NOT NULL)
*   `amount_paid` (REAL, NOT NULL)
*   `status` (TEXT, NOT NULL) - *e.g., 'Active' or 'Expired'*

### 5.5 `payments` Table
Logs all financial transactions related to package purchases/renewals.
*   `id` (INTEGER, PRIMARY KEY, AUTOINCREMENT)
*   `member_id` (INTEGER, FOREIGN KEY references members.id)
*   `package_id` (INTEGER, FOREIGN KEY references packages.id)
*   `amount` (REAL, NOT NULL)
*   `payment_date` (DATE, NOT NULL)
*   `payment_mode` (TEXT, NOT NULL) - *e.g., 'cash', 'upi', 'card'*

## 6. Implementation Details
*   **Raw SQL Queries:** To adhere to Database Management System (DBMS) principles, all database interactions (Select, Insert, Update, Delete, Joins) are executed using raw SQL commands via Python's `sqlite3` library, demonstrating a clear understanding of database operations without relying on an ORM (Object-Relational Mapper).
*   **Automated Status Updates:** A middleware function (`@app.before_request`) executes before every request to automatically check the `member_packages` table and update the status to 'Expired' if the `end_date` has passed, ensuring real-time accuracy on the dashboard.

## 7. Conclusion
The Gym Management System effectively demonstrates the practical application of database management concepts integrated with web development. The application successfully handles relational data, maintains referential integrity through foreign keys, and provides a seamless user experience for managing day-to-day gym activities.
