# Import the Flask module
from flask import Flask

# create app instance
app = Flask('My Hello World Application')

# Define route
@app.route('/')
def hello():
    # return the string
    return 'Good Morning, I love you lady at time now'

# check if script is being ran dirctly
if __name__ == '__main__':
    app.run(debug = True)