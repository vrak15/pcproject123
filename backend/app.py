@app.route('/hello')
def hello():
    return {"message": "Hello, World!"}

@app.route('/hello/<name>')
def hello_name(name):
    return {"message": f"Hello, {name}!"}
