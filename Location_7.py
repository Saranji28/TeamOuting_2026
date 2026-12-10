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
Answer2 = "PCTRIA"
Answer3 = "PNGI"
Answer4 = "PD"
Answer5 = "D"
Answer6 = "T"
Answer7 = "F"
Answer8 = "PSS"

Riddle1 = """To be updated 
"""
Riddle2 = """Burn the calories without any sweat, with the help of fallen sky \n
E"""
Riddle3 = """Burn the calories without any sweat, with the help of fallen sky \n
A"""
Riddle4 = """Burn the calories without any sweat, with the help of fallen sky \n
U"""
Riddle5 = """To be updated
"""
Riddle6 = """To be updated
"""
Riddle7 = """To be updated
"""
Riddle8 = """Burn the calories without any sweat, with the help of fallen sky \n
A"""

st.title("Digital Treasure Hunt - Rigid")

Team_Name = st.text_input("Team Name:")
Answer88 = st.text_input("Password:") 
if st.button("submit"):
    if Team_Name == Team1 and Answer88 == Answer1:
        st.success(Riddle1)
    elif Team_Name == Team2 and Answer88 == Answer2:
        st.success(Riddle2)
    elif Team_Name == Team3 and Answer88 == Answer3:
        st.success(Riddle3)
    elif Team_Name == Team4 and Answer88 == Answer4:
        st.success(Riddle4)
    elif Team_Name == Team5 and Answer88 == Answer5:
        st.success(Riddle5)
    elif Team_Name == Team6 and Answer88 == Answer6:
        st.success(Riddle6)
    elif Team_Name == Team7 and Answer88 == Answer7:
        st.success(Riddle7)
    elif Team_Name == Team8 and Answer88 == Answer8:
        st.success(Riddle8)
        

    else:
        st.error("Find your right QR")
