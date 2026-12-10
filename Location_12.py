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
Answer4 = "PDUORCE"
Answer5 = "PNOII"
Answer6 = "PNS"
Answer7 = "F"
Answer8 = "PSSAOPR"

Riddle1 = """To be updated 
"""
Riddle2 = """To be updated
"""
Riddle3 = """To be updated
"""
Riddle4 = """Congratulations!!! \n
You successfully finished the hunt!! \n
Solve the scramble word puzzle and Collect your gifts from the starting point! \n
R"""
Riddle5 = """Find the crowd that never moves, never speaks, yet grows every day \n
T"""
Riddle6 = """Find the crowd that never moves, never speaks, yet grows every day \n
I"""
Riddle7 = """To be updated
"""
Riddle8 = """Congratulations!!! \n
You successfully finished the hunt!! \n
Solve the scramble word puzzle and Collect your gifts from the starting point! \n
T"""

st.title("Digital Treasure Hunt - Rigid")

Team_Name = st.text_input("Team Name:")
Answer13 = st.text_input("Password:") 
if st.button("submit"):
    if Team_Name == Team1 and Answer13 == Answer1:
        st.success(Riddle1)
    elif Team_Name == Team2 and Answer13 == Answer2:
        st.success(Riddle2)
    elif Team_Name == Team3 and Answer13 == Answer3:
        st.success(Riddle3)
    elif Team_Name == Team4 and Answer13 == Answer4:
        st.success(Riddle4)
    elif Team_Name == Team5 and Answer13 == Answer5:
        st.success(Riddle5)
    elif Team_Name == Team6 and Answer13 == Answer6:
        st.success(Riddle6)
    elif Team_Name == Team7 and Answer13 == Answer7:
        st.success(Riddle7)
    elif Team_Name == Team8 and Answer13 == Answer8:
        st.success(Riddle8)

    else:
        st.error("Find your right QR")
