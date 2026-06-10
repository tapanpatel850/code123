import streamlit as st

st.title("Calculator")

no1 = st.text_input("Enter No 1 = ")
no2 = st.text_input("Enter No 2 = ")

if (st.button("ADD")):
    sum = no1 + no2
    st.write("Sum = ",sum)
    st.success("Sum Completed")
    st.balloons()
    
if (st.button("SUB")):
    sub = int(no1) - int(no2)
    st.write("Sub = ",sub)
    st.success("Sub Completed")
    st.balloons()

if (st.button("Mul")):
    mul = int(no1) * int(no2)
    st.write("Mul = ",mul)
    st.success("Mul Completed")
    st.balloons()

if (st.button("DIV")):
    div = int(no1) / int(no2)
    st.write("Div = ",div)
    st.success("Div Completed")
    st.balloons()