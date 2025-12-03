from flask import Flask, render_template,request;
app=Flask(__name__)
@app.route('/')
def index():
    return render_template("index.html")
@app.route("/submit", methods=["POST"])
def greets():
    fname=request.form['fname']
    lname=request.form['lname']
    age=request.form['age']
    phone=request.form['phone']
    return render_template('greeting.html', fname=fname, lname=lname, age=age, phone=phone)
if __name__=='__main__':
    app.run(debug=True)