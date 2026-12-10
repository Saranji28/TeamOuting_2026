import streamlit as st

Team1 = "BAHUBALI"
Team2 = "KANTARA"
Team3 = "JAILER"
Team4 = "DANGAL"
Team5 = "AVENGERS"
Team6 = "HARRYPOTTER"
Team7 = "DRISHYAM"
Team8 = "3IDIOTS"

Answer1 = "PLROFM"
Answer2 = "PCTR"
Answer3 = "PN"
Answer4 = "SARAN"
Answer5 = "SARAN"
Answer6 = "SARAN"
Answer7 = "PDEORVI"
Answer8 = "SARAN"

Riddle1 = """The least important route, until it suddenly becomes the most important \n
A"""
Riddle2 = """The least important route, until it suddenly becomes the most important \n
I"""
Riddle3 = """The least important route, until it suddenly becomes the most important \n
G"""
Riddle4 = """To be updated
"""
Riddle5 = """To be updated
"""
Riddle6 = """To be updated
"""
Riddle7 = """Congratulations!!! \n
You successfully finished the hunt!! \n
Solve the scramble word puzzle and Collect your gifts from the starting point! \n
R
"""
Riddle8 = """To be updated
"""

st.title("Digital Treasure Hunt - Rigid")

Team_Name = st.text_input("Team Name:")
Answer66 = st.text_input("Password:") 
if st.button("submit"):
    if Team_Name == Team1 and Answer66 == Answer1:
        st.success(Riddle1)
    elif Team_Name == Team2 and Answer66 == Answer2:
        st.success(Riddle2)
    elif Team_Name == Team3 and Answer66 == Answer3:
        st.success(Riddle3)
    elif Team_Name == Team4 and Answer66 == Answer4:
        st.success(Riddle4)
    elif Team_Name == Team5 and Answer66 == Answer5:
        st.success(Riddle5)
    elif Team_Name == Team6 and Answer66 == Answer6:
        st.success(Riddle6)
    elif Team_Name == Team7 and Answer66 == Answer7:
        st.success(Riddle7)
    elif Team_Name == Team8 and Answer66 == Answer8:
        st.success(Riddle8)

    else:
        st.error("Find your right QR")
