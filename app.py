from flask import Flask,request,render_template,redirect,url_for
import datetime
app=Flask(__name__)
users={}
statements={}
@app.route('/')
def home():
    return render_template('index.html')
@app.route('/register',methods=['GET','POST'])
def register():
    if request.method=='POST':
        uname=request.form['username']
        password=request.form['password']
        pin=request.form['pin']
        email=request.form['email']
        if uname not in users:
            users[uname]={'password':password,'pin':pin,'email':email,'amount':0}
            return redirect(url_for('login'))
        else:
            return 'account already existed'
    return render_template('register.html')
@app.route('/login',methods=['GET','POST'])
def login():
    if request.method=='POST':
        login_user_name=request.form['username']
        login_password=request.form['password']
        login_pin=request.form['pin']
        if login_user_name in users:
            stored_password=users[login_user_name]['password']
            if stored_password==login_password:
                stored_pin=users[login_user_name]['pin']
                if stored_pin==login_pin:
                     return redirect(url_for('dashboard',username=login_user_name))
                else:
                    return 'pin number wrong'
            else:
                return 'password wrong'
        else:
            return 'user not found'        
    
    return render_template('login.html')
@app.route('/dashboard/<username>')
def dashboard(username):
    return render_template('dashboard.html',username=username)
@app.route('/deposit/<username>',methods=['GET','POST'])
def deposit(username):
    if request.method=='POST':
        deposit_amount=int(request.form['amount'])
        if deposit_amount<0:
            return 'Invalid amount'
        elif deposit_amount>50000:
            return 'amount exceeded 50000 pls give less than 50000'
        elif deposit_amount >0 and deposit_amount<=50000:
            balance_amount=users[username]['amount']
            users[username]['amount']=balance_amount+deposit_amount
            deposite_data=datetime.datetime.now()
            data=(deposit_amount,deposite_data)
            if username in statements:
                statements[username]['deposit'].append(data)
            else:
                statements[username]={'deposit':[data]}
            return redirect(url_for('balance',username=username))
        else:
            return 'invalid data'    
    return render_template('deposit.html')
@app.route('/withdraw/<username>',methods=['GET','POST'])
def withdraw(username):
    if request.method=='POST':
        withdraw_amount=int(request.form['amount'])
        balance_amount=users[username]['amount']
        if withdraw_amount>balance_amount:
            return f'amount {withdraw_amount} exceeded than the balance {balance_amount}'
        elif withdraw_amount<=0:
            return f'invalid amount {withdraw_amount}'
        elif withdraw_amount >0 and withdraw_amount<=balance_amount:
            users[username]['amount']=users[username]['amount']-withdraw_amount
            withdraw_date=datetime.datetime.now()
            data=(withdraw_amount,withdraw_date)
            if 'withdraw' in statements[username]:
                statements[username]['withdraw'].append(data)
            else:
                statements[username]['withdraw']=[data]
            return redirect(url_for('balance',username=username))
        else:
            return 'invalid data'
    return render_template('withdraw.html',username=username)
@app.route('/balance/<username>')
def balance(username):
    balance_amount=users[username]['amount']
    return render_template('balance.html',balance_amount=balance_amount,username=username)
@app.route('/statementsdata/<username>')
def statementsdata(username):
    if username in statements:
        user_statements=statements[username]
        return render_template('statements.html',user_statements=user_statements)
    else:
        return 'No statements Found'
@app.route('/logout')
def logout():
    return redirect(url_for('login'))
@app.route('/accountdelete/<username>')
def accountdelete(username):
    users.pop(username)
    return redirect(url_for('home'))

app.run(debug=True,use_reloader=True)