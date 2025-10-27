
from flask import Flask, render_template_string, request, redirect, url_for
import sqlite3

app = Flask(__name__)

# Initialize SQLite database
conn = sqlite3.connect('bookings.db', check_same_thread=False)
c = conn.cursor()
c.execute("""CREATE TABLE IF NOT EXISTS bookings (
                id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT,
                email TEXT,
                phone TEXT,
                service TEXT,
                date TEXT,
                time TEXT,
                guests INTEGER,
                requests TEXT
            )""")
conn.commit()

# HTML templates
home_template = """
<!DOCTYPE html>
<html>
<head><title>Neville Farms Ghana</title></head>
<body>
    <h1>Welcome to Neville Farms Ghana</h1>
    <p>Experience nature, agriculture, and relaxation.</p>
    <a href="{{ url_for('book') }}">Book Now</a>
</body>
</html>
"""

booking_template = """
<!DOCTYPE html>
<html>
<head><title>Book Your Visit</title></head>
<body>
    <h2>Booking Form</h2>
    <form method="post">
        Name: <input type="text" name="name" required><br>
        Email: <input type="email" name="email" required><br>
        Phone: <input type="text" name="phone" required><br>
        Service:
        <select name="service">
            <option value="Farm Tour">Farm Tour</option>
            <option value="Lodging">Lodging</option>
            <option value="Event Hosting">Event Hosting</option>
            <option value="Produce Purchase">Produce Purchase</option>
        </select><br>
        Date: <input type="date" name="date" required><br>
        Time: <input type="time" name="time" required><br>
        Number of Guests: <input type="number" name="guests" required><br>
        Special Requests: <textarea name="requests"></textarea><br>
        <input type="submit" value="Confirm Booking">
    </form>
</body>
</html>
"""

confirmation_template = """
<!DOCTYPE html>
<html>
<head><title>Booking Confirmed</title></head>
<body>
    <h2>Thank you for booking!</h2>
    <p>Your booking for {{ service }} on {{ date }} at {{ time }} has been confirmed.</p>
    <p>We look forward to welcoming you, {{ name }}.</p>
    <a href="{{ url_for('home') }}">Back to Home</a>
</body>
</html>
"""

@app.route('/')
def home():
    return render_template_string(home_template)

@app.route('/book', methods=['GET', 'POST'])
def book():
    if request.method == 'POST':
        data = (
            request.form['name'],
            request.form['email'],
            request.form['phone'],
            request.form['service'],
            request.form['date'],
            request.form['time'],
            int(request.form['guests']),
            request.form['requests']
        )
        c.execute("""INSERT INTO bookings (name, email, phone, service, date, time, guests, requests)
                     VALUES (?, ?, ?, ?, ?, ?, ?, ?)""", data)
        conn.commit()
        return render_template_string(confirmation_template, name=data[0], service=data[3], date=data[4], time=data[5])
    return render_template_string(booking_template)

if __name__ == '__main__':
    app.run(debug=True)
