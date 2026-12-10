import streamlit as st

Team1 = "BAHUBALI"
Team2 = "KANTARA"
Team3 = "JAILER"
Team4 = "DANGAL"
Team5 = "AVENGERS"
Team6 = "HARRYPOTTER"
Team7 = "DRISHYAM"
Team8 = "3IDIOTS"

Answer1 = "P"
Answer2 = "P"
Answer3 = "P"
Answer4 = "P"
Answer5 = "P"
Answer6 = "P"
Answer7 = "P"
Answer8 = "P"

Riddle1 = """Visitors stop here before they are free to explore \n
L"""
Riddle2 = """There exists a battlefield without grass \n
C"""
Riddle3 = """Seek the place whose residents manufacture food, medicine and shade, yet receive neither salary nor recognition \n
N"""
Riddle4 = """losing energy somehow produces excitement \n
D"""
Riddle5 = """Input > Process > Output. Find the gateway to the unavoidable process \n
N"""
Riddle6 = """Locate the settlement whose residents are simultaneously engineers, architects, navigators, and musicians despite lacking formal education \n
N"""
Riddle7 = """Find the crowd that never moves, never speaks, yet grows every day \n
D"""
Riddle8 = """The least important route, until it suddenly becomes the most important \n
S"""

st.title("Digital Treasure Hunt - Rigid")

Team_Name = st.text_input("Team Name:")
Answer11 = st.text_input("Password:") 
if st.button("submit"):
    if Team_Name == Team1 and Answer11 == Answer1:
        st.success(Riddle1)
    elif Team_Name == Team2 and Answer11 == Answer2:
        st.success(Riddle2)
    elif Team_Name == Team3 and Answer11 == Answer3:
        st.success(Riddle3)
    elif Team_Name == Team4 and Answer11 == Answer4:
        st.success(Riddle4)
    elif Team_Name == Team5 and Answer11 == Answer5:
        st.success(Riddle5)
    elif Team_Name == Team6 and Answer11 == Answer6:
        st.success(Riddle6)
    elif Team_Name == Team7 and Answer11 == Answer7:
        st.success(Riddle7)
    elif Team_Name == Team8 and Answer11 == Answer8:
        st.success(Riddle8)

    else:
        st.error("Find your right QR")
