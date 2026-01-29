import mysql.connector

try:
    conn = mysql.connector.connect(
        host='127.0.0.1',
        user='root',
        password='1234',
        database='indigo'
    )

    if conn.is_connected():
        print('Connected successfully')

    mycursor = conn.cursor()

except mysql.connector.Error as err:
    print(f"Error: {err}")

# mycursor.execute("CREATE DATABASE indigo")
# conn.commit()

# create a table
# airport - airport_id|code|name|city
# mycursor.execute("""
#     CREATE TABLE airport(
#     airport_id int primary key,
#     code VARCHAR(20) not null,
#     name varchar(50) not null,
#     city varchar(50) not null
#     )
# """)
# conn.commit()


# insert into airport table
# mycursor.execute("""
#         insert into airport values
#         (1,'DEL','New Delhi','IGI'),
#         (2,'BLR','Bangalore','KIA'),
#         (3,'GUA','Guwahati','LGB')
# """)
# conn.commit()

mycursor.execute("""
    SELECT * FROM airport
    where airport_id>1
""")
data=mycursor.fetchall()
print(data)

for i in data:
    print(i[3])

# update
mycursor.execute("""
        UPDATE airport
        SET city='Guhati'
        where airport_id=3
""")
conn.commit()

mycursor.execute("""
    SELECT * FROM airport""")
data = mycursor.fetchall()
print(data)


# delete

mycursor.execute("""
    DELETE FROM airport
    where airport_id=2
""")
conn.commit()
mycursor.execute("""
    SELECT * FROM airport""")
data = mycursor.fetchall()
print(data)