from flask import Flask, render_template, request, flash, redirect, url_for

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'

# Ice cream flavors data
FLAVORS = [
    {
        'id': 1,
        'name': 'Classic Vanilla',
        'description': 'Rich, creamy vanilla bean ice cream made with real Madagascar vanilla.',
        'price': 4.50,
        'image': 'vanilla.jpeg'
    },
    {
        'id': 2,
        'name': 'Dark Chocolate',
        'description': 'Decadent Belgian dark chocolate ice cream for the true chocolate lover.',
        'price': 5.00,
        'image': 'chocolate.jpeg'
    },
    {
        'id': 3,
        'name': 'Fresh Strawberry',
        'description': 'Sweet strawberry ice cream made with locally sourced fresh berries.',
        'price': 5.00,
        'image': 'strawberry.jpeg'
    },
    {
        'id': 4,
        'name': 'Mint Chocolate Chip',
        'description': 'Refreshing mint ice cream loaded with rich chocolate chips.',
        'price': 5.50,
        'image': 'mint.jpeg'
    }
]

@app.route('/')
def home():
    return render_template('index.html', flavors=FLAVORS)

@app.route('/flavors')
def flavors():
    return render_template('flavors.html', flavors=FLAVORS)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        
        # Here you would typically save to database or send email
        flash(f'Thank you {name}! We received your message and will get back to you soon.', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

