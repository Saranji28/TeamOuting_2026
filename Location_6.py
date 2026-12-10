import streamlit as st

Team1 = "BAHUBALI"
Team2 = "KANTARA"
Team3 = "JAILER"
Team4 = "DANGAL"
Team5 = "AVENGERS"
Team6 = "HARRYPOTTER"
Team7 = "DRISHYAM"
Team8 = "3IDIOTS"

Answer1 = "PLROFMA"
Answer2 = "PCTRI"
Answer3 = "PNG"
Answer4 = "I"
Answer5 = "D"
Answer6 = "T"
Answer7 = "F"
Answer8 = "PS"

Riddle1 = """Congratulations!!! \n
You successfully finished the hunt!! \n
Solve the scramble word puzzle and Collect your gifts from the starting point! \n
T"""
Riddle2 = """losing energy somehow produces excitement \n
A"""
Riddle3 = """losing energy somehow produces excitement \n
I"""
Riddle4 = """To be updated
"""
Riddle5 = """To be updated
"""
Riddle6 = """To be updated
"""
Riddle7 = """To be updated
"""
Riddle8 = """losing energy somehow produces excitement \n
S"""

st.title("Digital Treasure Hunt - Rigid")

Team_Name = st.text_input("Team Name:")
Answer77 = st.text_input("Password:") 
if st.button("submit"):
    if Team_Name == Team1 and Answer77 == Answer1:
        st.success(Riddle1)
    elif Team_Name == Team2 and Answer77 == Answer2:
        st.success(Riddle2)
    elif Team_Name == Team3 and Answer77 == Answer3:
        st.success(Riddle3)
    elif Team_Name == Team4 and Answer77 == Answer4:
        st.success(Riddle4)
    elif Team_Name == Team5 and Answer77 == Answer5:
        st.success(Riddle5)
    elif Team_Name == Team6 and Answer77 == Answer6:
        st.success(Riddle6)
    elif Team_Name == Team7 and Answer77 == Answer7:
        st.success(Riddle7)
    elif Team_Name == Team8 and Answer77 == Answer8:
        st.success(Riddle8)

    else:
        st.error("Find your right QR")
