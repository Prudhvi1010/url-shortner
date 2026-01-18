import psycopg2

# conn = psycopg2.connect(host ='localhost',
#                        port = 5432,
#                        database = 'urls',
#                        user = 'postgres',
#                        password = 'admin',
#                        options ="-c search_path=public")

# cur = conn.cursor()
cur = ''

def insert_url(original_url,short_code):
   print('inside url')
   insert_query = """INSERT INTO url_table (original_url,short_code) VALUES (%s,%s) """
   cur.execute(insert_query,(original_url,short_code))
   conn.commit()
   return cur.rowcount

def get_url(short_code):
   get_query = """SELECT * from url_table where short_code = %s"""
   cur.execute(get_query,(short_code,))
   res = cur.fetchone()
   return res

def increment_vist_cnt(short_code):
   incr_query= """UPDATE url_table SET visit_count = visit_count +1 where short_code = %s"""
   cur.execute(incr_query,(short_code,))
   conn.commit()
   return cur.rowcount

def get_all_url():
   get_all_query = """SELECT original_url,short_code,visit_count FROM url_table order by id desc"""
   cur.execute(get_all_query)
   return cur.fetchall()

def delete_url_by_code(short_url):
   del_query = """DELETE FROM url_table where short_code = %s"""
   cur.execute(del_query,(short_url,))
   conn.commit()
   return cur.rowcount


