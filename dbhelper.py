import mysql.connector

class DB:
    def __init__(self):
        try:
            self.conn = mysql.connector.connect(
                host='127.0.0.1',
                user='root',
                password='1234',
                database='olympics'
            )

            if self.conn.is_connected():
                print('Connected successfully')

            self.mycursor = self.conn.cursor()

        except mysql.connector.Error as err:
            print(f"Error: {err}")

    def fetch_City_Name(self):

        city=[]
        self.mycursor.execute('''SELECT distinct(source)
                            FROM flights
                            UNION 
                            SELECT distinct(destination)
                            FROM flights''')

        data=self.mycursor.fetchall()

        for i in data:
            city.append(i[0])

        return city

    def fetch_all_flights(self, source, destination):

        self.mycursor.execute("""
        SELECT Airline,source,destination,route,duration,price FROM flights
        where source='{}' and destination='{}'
        """.format(source, destination))

        data= self.mycursor.fetchall()

        return data

    def fetch_flights_frequency(self):

        airline=[]
        frequency=[]

        self.mycursor.execute("""
        Select airline,COUNT(*) from flights
        group by airline""")

        data=self.mycursor.fetchall()

        for item in data:
            airline.append(item[0])
            frequency.append(item[1])

        return airline,frequency


    def fetch_busiest_airport(self):

        city1=[]
        frequency1=[]

        self.mycursor.execute("""
        select Source, COUNT(*) as frequency1 FROM (Select SOURCE FROM flights
                                                    UNION ALL
                                                    select Destination from flights
                                                    ) t
        group by t.Source
        order by frequency1 DESC""")

        data = self.mycursor.fetchall()

        for item in data:
            city1.append(item[0])
            frequency1.append(item[1])

        return city1,frequency1

    def fetch_num_flights(self):

        date_of_journey =[]
        num_of_flights=[]
        self.mycursor.execute("""select date_of_journey, COUNT(*) as num_of_flights from flights
                                    group by date_of_journey 
                                    order by date_of_journey """)

        data = self.mycursor.fetchall()

        for item in data:
            date_of_journey.append(item[0])
            num_of_flights.append(item[1])

        return date_of_journey,num_of_flights