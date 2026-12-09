import streamlit as st

Team1 = "Bahubali"
Team2 = "Kantara"
Team3 = "Jailer"
Team4 = "Vikram"
Team5 = "Avengers"
Team6 = "Harry Potter"
Team7 = "Dhrishyam"
Team8 = "3 Idiots"
Team9 = "Dangal"

Answer1 = "R"
Answer2 = "I"
Answer3 = "G"
Answer4 = "I"
Answer5 = "D"
Answer6 = "T"
Answer7 = "F"
Answer8 = "M"
Answer9 = "C"

Riddle1 = """To be updated 
"""
Riddle2 = """To be updated
"""
Riddle3 = """To be updated
"""
Riddle4 = """To be updated
"""
Riddle5 = """To be updated
"""
Riddle6 = """To be updated
"""
Riddle7 = """To be updated
"""
Riddle8 = """To be updated
"""
Riddle9 = """To be updated
"""

st.title("Digital Treasure Hunt - Rigid")

Team_Name = st.text_input("Team Name:")
Answer10 = st.text_input("Password:") 
if st.button("submit"):
    if Team_Name == Team1 and Answer10 == Answer1:
        st.success(Riddle1)
    elif Team_Name == Team2 and Answer10 == Answer2:
        st.success(Riddle2)
    elif Team_Name == Team3 and Answer10 == Answer3:
        st.success(Riddle3)
    elif Team_Name == Team4 and Answer10 == Answer4:
        st.success(Riddle4)
    elif Team_Name == Team5 and Answer10 == Answer5:
        st.success(Riddle5)
    elif Team_Name == Team6 and Answer10 == Answer6:
        st.success(Riddle6)
    elif Team_Name == Team7 and Answer10 == Answer7:
        st.success(Riddle7)
    elif Team_Name == Team8 and Answer10 == Answer8:
        st.success(Riddle8)
    elif Team_Name == Team9 and Answer10 == Answer9:
        st.success(Riddle9)

    else:
        st.error("Find your right QR")
