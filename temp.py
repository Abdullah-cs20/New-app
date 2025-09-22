import streamlit as st


name = st.text_input("Enter your name: ")

st.subheader(name)

date  = st.date_input("Enter your DOB: ")
st.text(date)

age = st.number_input("Enter your age: ")
print(age)

st.video("https://youtu.be/78uTcs-uvvY?si=br76_7wcrWDxy7PN")