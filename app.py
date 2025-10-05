from flask import Flask, render_template, jsonify

# Create a Flask application instance
app = Flask(__name__)

# Define a route and a view function
# The @app.route('/') decorator maps the root URL to this function.
@app.route('/')
def hello_world():
    return render_template('map.html')

@app.route('/geojson')
def geojson():
    with open("static/datageo-EROSIVIDADE_IPA_2022_POL.geojson", "r") as f:
        content = f.read()
        return jsonify(content)

# Another route example
@app.route('/about')
def about():
    return 'This is a simple Flask application.'

# The standard way to run the application
if __name__ == '__main__':
    # 'debug=True' enables the debugger and auto-reloader
    app.run(debug=True)