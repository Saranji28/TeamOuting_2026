import streamlit as st

Team1 = "BAHUBALI"
Team2 = "KANTARA"
Team3 = "JAILER"
Team4 = "DANGAL"
Team5 = "AVENGERS"
Team6 = "HARRYPOTTER"
Team7 = "DRISHYAM"
Team8 = "3IDIOTS"

Answer1 = "R"
Answer2 = "I"
Answer3 = "G"
Answer4 = "PDUORC"
Answer5 = "PNOI"
Answer6 = "PN"
Answer7 = "F"
Answer8 = "PSSAOP"
Answer9 = "C"

Riddle1 = """To be updated 
"""
Riddle2 = """To be updated
"""
Riddle3 = """To be updated
"""
Riddle4 = """Hundreds of journeys pause here, yet none truly end \n
E"""
Riddle5 = """Hundreds of journeys pause here, yet none truly end \n
I"""
Riddle6 = """Hundreds of journeys pause here, yet none truly end \n
S"""
Riddle7 = """To be updated
"""
Riddle8 = """Hundreds of journeys pause here, yet none truly end \n
R"""

st.title("Digital Treasure Hunt - Rigid")

Team_Name = st.text_input("Team Name:")
Answer12 = st.text_input("Password:") 
if st.button("submit"):
    if Team_Name == Team1 and Answer12 == Answer1:
        st.success(Riddle1)
    elif Team_Name == Team2 and Answer12 == Answer2:
        st.success(Riddle2)
    elif Team_Name == Team3 and Answer12 == Answer3:
        st.success(Riddle3)
    elif Team_Name == Team4 and Answer12 == Answer4:
        st.success(Riddle4)
    elif Team_Name == Team5 and Answer12 == Answer5:
        st.success(Riddle5)
    elif Team_Name == Team6 and Answer12 == Answer6:
        st.success(Riddle6)
    elif Team_Name == Team7 and Answer12 == Answer7:
        st.success(Riddle7)
    elif Team_Name == Team8 and Answer12 == Answer8:
        st.success(Riddle8)

    else:
        st.error("Find your right QR")
