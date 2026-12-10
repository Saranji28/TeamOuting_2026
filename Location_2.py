import streamlit as st

Team1 = "BAHUBALI"
Team2 = "KANTARA"
Team3 = "JAILER"
Team4 = "DANGAL"
Team5 = "AVENGERS"
Team6 = "HARRYPOTTER"
Team7 = "DRISHYAM"
Team8 = "3IDIOTS"

Answer1 = "PLR"
Answer2 = "PCT"
Answer3 = "PNG"
Answer4 = "PDU"
Answer5 = "PNO"
Answer6 = "PNS"
Answer7 = "PDE"
Answer8 = "PSS"

Riddle1 = """There exists a battlefield without grass \n
O"""
Riddle2 = """Seek the place whose residents manufacture food, medicine and shade, yet receive neither salary nor recognition \n
R"""
Riddle3 = """losing energy somehow produces excitement \n
I"""
Riddle4 = """Input > Process > Output. Find the gateway to the unavoidable process \n
O"""
Riddle5 = """Locate the settlement whose residents are simultaneously engineers, architects, navigators, and musicians despite lacking formal education \n
I"""
Riddle6 = """Find the crowd that never moves, never speaks, yet grows every day \n
I"""
Riddle7 = """Before code, before contracts, before kingdoms, humanity discovered a way to multiply a single thought \n
O"""
Riddle8 = """Burn the calories without any sweat, with the help of fallen sky \n
A"""

st.title("Digital Treasure Hunt - Rigid")

Team_Name = st.text_input("Team Name:")
Answer33 = st.text_input("Password:") 
if st.button("submit"):
    if Team_Name == Team1 and Answer33 == Answer1:
        st.success(Riddle1)
    elif Team_Name == Team2 and Answer33 == Answer2:
        st.success(Riddle2)
    elif Team_Name == Team3 and Answer33 == Answer3:
        st.success(Riddle3)
    elif Team_Name == Team4 and Answer33 == Answer4:
        st.success(Riddle4)
    elif Team_Name == Team5 and Answer33 == Answer5:
        st.success(Riddle5)
    elif Team_Name == Team6 and Answer33 == Answer6:
        st.success(Riddle6)
    elif Team_Name == Team7 and Answer33 == Answer7:
        st.success(Riddle7)
    elif Team_Name == Team8 and Answer33 == Answer8:
        st.success(Riddle8)

    else:
        st.error("Find your right QR")
