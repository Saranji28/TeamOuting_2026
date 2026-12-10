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
Answer4 = "I"
Answer5 = "PNOIIT"
Answer6 = "PNSI"
Answer7 = "PD"
Answer8 = "M"


Riddle1 = """To be updated 
"""
Riddle2 = """To be updated
"""
Riddle3 = """To be updated
"""
Riddle4 = """To be updated
"""
Riddle5 = """Visitors stop here before they are free to explore \n
S"""
Riddle6 = """Visitors stop here before they are free to explore \n
T"""
Riddle7 = """Visitors stop here before they are free to explore \n
E"""
Riddle8 = """To be updated
"""

st.title("Digital Treasure Hunt - Rigid")

Team_Name = st.text_input("Team Name:")
Answer14 = st.text_input("Password:") 
if st.button("submit"):
    if Team_Name == Team1 and Answer14 == Answer1:
        st.success(Riddle1)
    elif Team_Name == Team2 and Answer14 == Answer2:
        st.success(Riddle2)
    elif Team_Name == Team3 and Answer14 == Answer3:
        st.success(Riddle3)
    elif Team_Name == Team4 and Answer14 == Answer4:
        st.success(Riddle4)
    elif Team_Name == Team5 and Answer14 == Answer5:
        st.success(Riddle5)
    elif Team_Name == Team6 and Answer14 == Answer6:
        st.success(Riddle6)
    elif Team_Name == Team7 and Answer14 == Answer7:
        st.success(Riddle7)
    elif Team_Name == Team8 and Answer14 == Answer8:
        st.success(Riddle8)
    

    else:
        st.error("Find your right QR")