from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__)

# الباسوورد اللي مريومة هتدخل بيه
PASSWORD = "love"

@app.route('/', methods=['GET', 'POST'])
def login():
    error = None
    if request.method == 'POST':
        # بنشوف لو مريومة كتبت الباسوورد صح
        if request.form['password'] == PASSWORD:
            return redirect(url_for('love_page'))
        else:
            # الرسالة اللذيذة اللي طلبتها لو كتبت غلط
            error = "لأ يا بطتي مش هو ده الباسوورد! ركزي كده اخص عليكي😢"
    return render_template('login.html', error=error)

@app.route('/my-queen')
def love_page():
    return render_template('index.html')

if __name__ == '__main__':
    app.run(debug=True)