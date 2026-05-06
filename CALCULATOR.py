import streamlit as st

st.title("Calculator program...")

operator = st.selectbox(
    "Select your option:",
    ["+", "-", "*", "/"]
)

if operator == '+':
    values = st.text_input("Please enter values separated by comma:")
    if values:
        values_list = [float(i) for i in values.split(',')]
        st.write("Addition of all the values", sum(values_list))

elif operator == '-':
    val1 = st.text_input("Please enter first value:")
    val2 = st.text_input("Please enter second value:")
    if val1 and val2:
        val1 = float(val1)
        val2 = float(val2)
        st.write(f"{val1}-{val2}={val1-val2}")
        st.write(f"{val2}-{val1}={val2-val1}")

elif operator == '*':
    values = st.text_input("Please enter values separated by comma:")
    if values:
        values_list = [float(i) for i in values.split(',')]
        result = 1
        for i in values_list:
            result = result * i
            st.write("Multiplication of all the values: ", result)

elif operator == '/':
    val1 = st.text_input("Please enter first value:")
    val2 = st.text_input("Please enter second value:")
    if val1 and val2:
        val1 = float(val1)
        val2 = float(val2)
        if val2 != 0:
            st.write(f"{val1}/{val2}={val1/val2}")
            st.write(f"{val1}/{val2}={(val1/val2):.2f}")
        else:
            st.write("You can not divide by zero")

else:
    st.write("Invalid operator, try again...")