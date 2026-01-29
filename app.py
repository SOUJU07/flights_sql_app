import streamlit as st
from dbhelper import DB
import plotly.express as px


db=DB()

st.sidebar.title('Flights Analytics')

user_input=st.sidebar.selectbox('Menu',['Select One','Check Flight','Analytics'])

if user_input=='Check Flight':
    st.title('Check Flights')
    col1,col2 = st.columns(2)

    city = db.fetch_City_Name()
    with col1:
        source=st.selectbox('Source',sorted(city))
    with col2:
        destination=st.selectbox('Destination',sorted(city))

    if st.button('Search'):
        result =db.fetch_all_flights(source,destination)
        st.dataframe(result)
elif user_input=='Analytics':
    st.title('Flight Analytics')

    airline,frequency = db.fetch_flights_frequency()
    fig = px.pie(
        names=airline,
        values=frequency
    )

    st.plotly_chart(fig)

    airport,frequency1=db.fetch_busiest_airport()
    fig = px.bar(
        x=airport,
        y=frequency1
    )

    st.plotly_chart(fig)

    date, number = db.fetch_num_flights()
    fig = px.line(
        x=date,
        y=number
    )

    st.plotly_chart(fig)

else:
    st.title('Flight Status Dashboard using SQL')