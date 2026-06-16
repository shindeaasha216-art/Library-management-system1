from flask import Flask , render_template,request,redirect,url_for
import pyodbc
app=Flask(__name__)
conn=pyodbc.connect(
    'DRIVER={SQL Server};'
    'SERVER=DESKTOP-FVECEG9;'
    'DATABASE=LibraryDB;'
    'Trusted_Connection=yes'
)
cursor=conn.cursor()
@app.route('/')
def home():
    return render_template('home.html')
@app.route('/add_book',methods=['GET','POST'])
def add_book():
    if request.method=='POST':
        bookname=request.form['bookname']
        authorname=request.form['authorname']
        quantity=request.form['quantity']
        
        query='''
        INSERT INTO Books(BookName,AuthorName,Quantity)
        VALUES(?,?,?)
'''
        cursor.execute(query,(bookname,authorname,quantity))
        conn.commit()
        return redirect(url_for('view_books'))
    return render_template('add_book.html')
@app.route('/view_books')
def view_books():
    cursor.execute("SELECT * FROM Books")
    books=cursor.fetchall()
    return render_template('view_books.html',books=books)
@app.route('/delete_book',methods=['GET','POST'])
def delete_book():
    if request.method=="POST":
        bookid=request.form['bookid']
        query="DELETE FROM Books WHERE BookID=?"
        cursor.execute(query,(bookid,))
        conn.commit()
        return redirect(url_for('view_books'))
    return render_template('delete_book.html')
@app.route('/search_book',methods=['GET','POST'])
def search_book():
    books=[]
    if request.method=="POST":
        bookname=request.form['bookname']
        query="SELECT * FROM Books WHERE BookName LIKE ?"
        cursor.execute(query,('%'+bookname+'%',))
        books=cursor.fetchall()
    return render_template('search_book.html',books=books)
@app.route('/issue_book',methods=['GET','POST'])
def issue_book():
    if request.method=="POST":
        bookid=request.form['bookid']
        studentname=request.form['studentname']
        issuedate=request.form['issuedate']
        returndate=request.form['returndate']
        query='''INSERT INTO IssueBooks(BookID,StudentName,IssueDate,ReturnDate)
        VALUES(?,?,?,?)'''
        cursor.execute(query,(bookid,studentname,issuedate,returndate))
        conn.commit()
        return redirect(url_for('view_books'))
    return render_template('issue_book.html')
@app.route('/return_book',methods=['GET','POST']) 
def return_book():
    if request.method=="POST":
        issueid=request.form['issueid']
        query="DELETE FROM IssueBooks WHERE IssueID=?"
        cursor.execute(query,(issueid,))
        conn.commit()
        return redirect(url_for('view_books'))
    return render_template('return_book.html')
if __name__ == "__main__":
    app.run(debug=True)     
    

