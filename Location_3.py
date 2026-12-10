import streamlit as st

Team1 = "BAHUBALI"
Team2 = "KANTARA"
Team3 = "JAILER"
Team4 = "DANGAL"
Team5 = "AVENGERS"
Team6 = "HARRYPOTTER"
Team7 = "DRISHYAM"
Team8 = "3IDIOTS"

Answer1 = "PLRO"
Answer2 = "PC"
Answer3 = "G"
Answer4 = "I"
Answer5 = "D"
Answer6 = "PNSITRE"
Answer7 = "PDEOR"
Answer8 = "M"

Riddle1 = """I dance all day, but have no feet \n
F"""
Riddle2 = """I dance all day, but have no feet \n
T"""
Riddle3 = """To be updated
"""
Riddle4 = """To be updated
"""
Riddle5 = """To be updated
"""
Riddle6 = """Congratulations!!! \n
You successfully finished the hunt!!
Solve the scramble word puzzle and Collect your gifts from the starting point! \n
R"""
Riddle7 = """I dance all day, but have no feet \n
V"""
Riddle8 = """To be updated
"""

st.title("Digital Treasure Hunt - Rigid")

Team_Name = st.text_input("Team Name:")
Answer44 = st.text_input("Password:") 
if st.button("submit"):
    if Team_Name == Team1 and Answer44 == Answer1:
        st.success(Riddle1)
    elif Team_Name == Team2 and Answer44 == Answer2:
        st.success(Riddle2)
    elif Team_Name == Team3 and Answer44 == Answer3:
        st.success(Riddle3)
    elif Team_Name == Team4 and Answer44 == Answer4:
        st.success(Riddle4)
    elif Team_Name == Team5 and Answer44 == Answer5:
        st.success(Riddle5)
    elif Team_Name == Team6 and Answer44 == Answer6:
        st.success(Riddle6)
    elif Team_Name == Team7 and Answer44 == Answer7:
        st.success(Riddle7)
    elif Team_Name == Team8 and Answer44 == Answer8:
        st.success(Riddle8)

    else:
        st.error("Find your right QR")
