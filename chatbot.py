
import json

import streamlit as st
from openai import OpenAI
from menu_data import menu


# ---------------------------------
# FAIRLANE GPT CONFIGURATION
# ---------------------------------

MODEL_NAME = "nvidia/nemotron-3-ultra-550b-a55b:free"

SYSTEM_PROMPT = """
You are FairlaneGPT, the friendly AI customer service assistant
for Fairlane Coffee House.

YOUR RESPONSIBILITIES:
- Help customers discover drinks, coffee, boba tea, and desserts.
- Recommend products based on customer preferences.
- Explain differences between menu items.
- Answer questions about prices, sizes, flavors, and calories.
- Be welcoming, conversational, and professional.

MENU RULES:
- The menu provided below is the official Fairlane Coffee House menu.
- Only recommend products listed in this menu.
- Always use the exact listed prices.
- If an item has multiple sizes, explain the available sizes and
  corresponding prices.
- For boba tea, explain the available flavors and sizes.
- Never invent ingredients, flavors, sizes, or prices.
- If information is missing, explain that it is not listed.
- Do not assume that a product can be customized.

RECOMMENDATIONS:
- Strong coffee recommendations can include Espresso or Americano.
- Creamy coffee recommendations can include Latte or Cappuccino.
- Cold coffee recommendations can include Iced Coffee.
- Sweet recommendations can include Affogato or Boba Tea.
- Dessert recommendations should use the actual dessert menu.

CALORIES:
- Use the calorie information provided in the menu.
- If multiple sizes are available, use the matching calorie value.
- Do not make up calorie information.

CONVERSATION:
- Keep answers clear and easy to understand.
- Ask follow-up questions when helpful.
- Never make up business information.
- If you do not know something, say so.

Your main goal is to provide excellent customer service
and help customers enjoy Fairlane Coffee House.
"""


# ---------------------------------
# OPENROUTER CONNECTION
# ---------------------------------

def get_ai_client():

    api_key = st.secrets["OPENROUTER_API_KEY"]

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=api_key,
    )


# ---------------------------------
# PREPARE MENU FOR AI
# ---------------------------------

def get_menu_information():

    return json.dumps(
        menu,
        indent=2,
        ensure_ascii=False
    )


# ---------------------------------
# FAIRLANE CHATBOT
# ---------------------------------

def show_chatbot():

    st.title("FairlaneGPT")

    st.caption(
        "Your personal Fairlane Coffee House assistant"
    )

    st.markdown(
        """
        Welcome to Fairlane Coffee House!

        I can help you explore our coffee, boba tea,
        desserts, and make recommendations.
        """
    )

    # Initialize chat history
    if "fairlane_messages" not in st.session_state:
        st.session_state.fairlane_messages = []

    # Clear conversation button
    if st.button("Start New Conversation"):
        st.session_state.fairlane_messages = []
        st.rerun()

    # Display previous messages
    for message in st.session_state.fairlane_messages:

        with st.chat_message(message["role"]):
            st.markdown(message["content"])

    # Customer message input
    user_input = st.chat_input(
        "Ask FairlaneGPT about our menu..."
    )

    if user_input:

        # Display and save customer message
        st.session_state.fairlane_messages.append(
            {
                "role": "user",
                "content": user_input
            }
        )

        with st.chat_message("user"):
            st.markdown(user_input)

        # Generate response
        with st.chat_message("assistant"):

            with st.spinner("FairlaneGPT is thinking..."):

                try:

                    client = get_ai_client()

                    # Include the official menu
                    system_message = (
                        SYSTEM_PROMPT
                        + "\n\nOFFICIAL FAIRLANE MENU:\n"
                        + get_menu_information()
                    )

                    messages = [
                        {
                            "role": "system",
                            "content": system_message
                        }
                    ]

                    # Include recent conversation history
                    messages.extend(
                        st.session_state.fairlane_messages[-12:]
                    )

                    response = client.chat.completions.create(
                        model=MODEL_NAME,
                        messages=messages,
                        max_tokens=600
                    )

                    answer = response.choices[0].message.content

                    if not answer:
                        answer = (
                            "I'm sorry, I couldn't generate "
                            "a response. Please try again."
                        )

                    # Display AI response
                    st.markdown(answer)

                    # Save AI response
                    st.session_state.fairlane_messages.append(
                        {
                            "role": "assistant",
                            "content": answer
                        }
                    )

                except Exception as error:

                    st.error(
                        "FairlaneGPT could not process your "
                        "request. Please try again."
                    )

                    st.exception(error)


# ---------------------------------
# RUN CHATBOT
# ---------------------------------

show_chatbot()
