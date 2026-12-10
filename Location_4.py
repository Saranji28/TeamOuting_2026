import streamlit as st

Team1 = "BAHUBALI"
Team2 = "KANTARA"
Team3 = "JAILER"
Team4 = "DANGAL"
Team5 = "AVENGERS"
Team6 = "HARRYPOTTER"
Team7 = "DRISHYAM"
Team8 = "3IDIOTS"

Answer1 = "PLROF"
Answer2 = "PCT"
Answer3 = "G"
Answer4 = "I"
Answer5 = "D"
Answer6 = "T"
Answer7 = "PDEORV"
Answer8 = "M"

Riddle1 = """Seek the place whose residents manufacture food, medicine and shade, yet receive neither salary nor recognition \n
M"""
Riddle2 = """Seek the place whose residents manufacture food, medicine and shade, yet receive neither salary nor recognition \n
R"""
Riddle3 = """To be updated
"""
Riddle4 = """To be updated
"""
Riddle5 = """To be updated
"""
Riddle6 = """To be updated
"""
Riddle7 = """Seek the place whose residents manufacture food, medicine and shade, yet receive neither salary nor recognition \n
I"""
Riddle8 = """To be updated
"""

st.title("Digital Treasure Hunt - Rigid")

Team_Name = st.text_input("Team Name:")
Answer55 = st.text_input("Password:") 
if st.button("submit"):
    if Team_Name == Team1 and Answer55 == Answer1:
        st.success(Riddle1)
    elif Team_Name == Team2 and Answer55 == Answer2:
        st.success(Riddle2)
    elif Team_Name == Team3 and Answer55 == Answer3:
        st.success(Riddle3)
    elif Team_Name == Team4 and Answer55 == Answer4:
        st.success(Riddle4)
    elif Team_Name == Team5 and Answer55 == Answer5:
        st.success(Riddle5)
    elif Team_Name == Team6 and Answer55 == Answer6:
        st.success(Riddle6)
    elif Team_Name == Team7 and Answer55 == Answer7:
        st.success(Riddle7)
    elif Team_Name == Team8 and Answer55 == Answer8:
        st.success(Riddle8)

    else:
        st.error("Find your right QR")
