import streamlit as st

Team1 = "BAHUBALI"
Team2 = "KANTARA"
Team3 = "JAILER"
Team4 = "DANGAL"
Team5 = "AVENGERS"
Team6 = "HARRYPOTTER"
Team7 = "DRISHYAM"
Team8 = "3IDIOTS"


Answer1 = "PL"
Answer2 = "PC"
Answer3 = "PN"
Answer4 = "PD"
Answer5 = "PN"
Answer6 = "PN"
Answer7 = "PD"
Answer8 = "PS"


Riddle1 = """Before code, before contracts, before kingdoms, humanity discovered a way to multiply a single thought \n
R"""
Riddle2 = """I dance all day, but have no feet \n
T"""
Riddle3 = """The least important route, until it suddenly becomes the most important \n
G"""
Riddle4 = """Burn the calories without any sweat, with the help of fallen sky \n
U"""
Riddle5 = """find the laboratory where gravity first becomes fun \n
O"""
Riddle6 = """Hundreds of journeys pause here, yet none truly end \n
S"""
Riddle7 = """Visitors stop here before they are free to explore \n
E"""
Riddle8 = """losing energy somehow produces excitement \n
S"""

st.title("Digital Treasure Hunt - Rigid")

Team_Name = st.text_input("Team Name:")
Answer22 = st.text_input("Password:") 
if st.button("submit"):
    if Team_Name == Team1 and Answer22 == Answer1:
        st.success(Riddle1)
    elif Team_Name == Team2 and Answer22 == Answer2:
        st.success(Riddle2)
    elif Team_Name == Team3 and Answer22 == Answer3:
        st.success(Riddle3)
    elif Team_Name == Team4 and Answer22 == Answer4:
        st.success(Riddle4)
    elif Team_Name == Team5 and Answer22 == Answer5:
        st.success(Riddle5)
    elif Team_Name == Team6 and Answer22 == Answer6:
        st.success(Riddle6)
    elif Team_Name == Team7 and Answer22 == Answer7:
        st.success(Riddle7)
    elif Team_Name == Team8 and Answer22 == Answer8:
        st.success(Riddle8)

    else:
        st.error("Find your right QR")
