import random
import string
from flask import Flask, request, redirect, render_template
from models import *


app = Flask(__name__)

def generate_short_code(length = 6 ):
   return ''.join(random.choices(string.ascii_letters + string.digits,k=length))

@app.route("/",methods = ['GET','POST'])
def index_page():
   if request.method == 'POST':
       #generate short url and insert to db
       original_url = request.form['url']
       short_url = generate_short_code()
       insert_url(original_url,short_url)
       return redirect("/")
   all_urls=get_all_url()

   return render_template('index.html',all_urls = all_urls)

@app.route("/<short_code>")
def redirect_url(short_code):
   url_data = get_url(short_code)
   if url_data:
       url = url_data[1]
       increment_vist_cnt(short_code)
       if not url.startswith(('http://', 'https://')):
           url = 'http://' + url
       return redirect(url)
   return render_template('404.html'),404

@app.route("/delete/<short_code>" , methods = ['POST'])
def delete_url(short_code):
   delete_url_by_code(short_code)
   return redirect("/")

if __name__ == '__main__':
   app.run(debug=True)
