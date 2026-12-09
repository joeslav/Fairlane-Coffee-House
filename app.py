
import streamlit as st

# Define the website pages
main_page = st.Page(
    "main_page.py",
    title="Main Page",
    icon="☕"
)

login_page = st.Page(
    "login_page.py",
    title="Login Page",
    icon="👤"
)

chatbot_page = st.Page(
    "chatbot.py",
    title="FairlaneGPT",
    icon="🤖"
)

marketing_page = st.Page(
    "marketing_studio.py",
    title="AI Marketing Studio",
    icon="📈"
)

game_page = st.Page(
    "fairlane_match.py",
    title="Fairlane Match",
    icon="🎮"
)

# Set up website navigation
pg = st.navigation(
    [
        main_page,
        chatbot_page,
        marketing_page,
        login_page,
        game_page
    ]
)
# Run the selected page
pg.run()




