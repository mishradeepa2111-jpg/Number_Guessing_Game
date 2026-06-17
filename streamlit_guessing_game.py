import streamlit as st
import random
st.title("Number Guessing Game")
st.write("Thinking the number between 1-100")

# session state: store secret no and attempts
if 'secret' not in st.session_state:
    st.session_state.secret=random.randint(1,100)
    st.session_state.attempts=0
    st.session_state.game_over=False
if not st.session_state.game_over:
    guess=st.number_input("Enter your guess",min_value=1,max_value=100,step=1)
    if st.button("Submit guess"):
        st.session_state.attempts+=1
        if guess<st.session_state.secret:
            st.warning("Too low ! Try higher value")
        elif guess>st.session_state.secret:
            st.warning("Too high ! Try Lower ")
        else: 
            st.success(f"Congratulations ! You guessed it correctly in {st.session_state.attempts} attempts")
            st.session_state.game_over=True

if st.session_state.game_over:
    if st.button("Play Again"):
         st.session_state.secret=random.randint(1,100)
         st.session_state.attempts=0
         st.session_state.game_over=False