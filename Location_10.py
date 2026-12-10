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
Answer3 = "PNGIATI"
Answer4 = "PDUOR"
Answer5 = "PNO"
Answer6 = "T"
Answer7 = "F"
Answer8 = "M"

Riddle1 = """To be updated 
"""
Riddle2 = """To be updated
"""
Riddle3 = """Congratulations!!! \n
You successfully finished the hunt!! \n
Solve the scramble word puzzle and Collect your gifts from the starting point! \n
N"""
Riddle4 = """Locate the settlement whose residents are simultaneously engineers, architects, navigators, and musicians despite lacking formal education \n
C"""
Riddle5 = """Locate the settlement whose residents are simultaneously engineers, architects, navigators, and musicians despite lacking formal education \n
I"""
Riddle6 = """To be updated
"""
Riddle7 = """To be updated
"""
Riddle8 = """To be updated
"""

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
