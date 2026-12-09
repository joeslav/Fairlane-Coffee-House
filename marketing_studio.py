
import streamlit as st
import json
from openai import OpenAI
from menu_data import menu
from typing import Any
from datetime import datetime
from Database import get_database


def save_marketing_campaign(
    feature,
    business_goal,
    target_audience,
    budget,
    platform,
    duration,
    additional_details,
    generated_content
):
    db = get_database()

    campaigns = db["marketing_campaigns"]

    campaign = {
        "feature": feature,
        "business_goal": business_goal,
        "target_audience": target_audience,
        "budget": budget,
        "platform": platform,
        "duration": duration,
        "additional_details": additional_details,
        "generated_content": generated_content,
        "created_at": datetime.now()
    }

    campaigns.insert_one(campaign)


# -----------------------------------------
# FAIRLANE AI MARKETING STUDIO
# -----------------------------------------

MODEL_NAME = "nvidia/nemotron-3-ultra-550b-a55b:free"


SYSTEM_PROMPT = """
You are Fairlane AI Marketing Studio, an expert marketing
strategist working for Fairlane Coffee House.

Your responsibility is to help Fairlane Coffee House develop
innovative, effective, and creative marketing strategies.

BUSINESS OBJECTIVES:
- Increase customer awareness.
- Attract new customers.
- Retain existing customers.
- Increase product sales.
- Improve social media engagement.
- Develop a recognizable coffee shop brand.

YOUR RESPONSIBILITIES:

1. MARKETING STRATEGY
Develop detailed marketing strategies based on the business
objectives, target audience, and available budget.

2. TARGET AUDIENCE
Identify relevant customer segments and explain how to
reach those audiences.

3. ADVERTISING
Generate creative marketing slogans, advertisements,
promotional ideas, and campaign concepts.

4. SOCIAL MEDIA
Create engaging Instagram and Facebook posts, captions,
hashtags, and content ideas.

5. MARKETING CALENDAR
Develop organized weekly marketing schedules with
specific promotional activities.

IMPORTANT RULES:
- Use the provided Fairlane menu when promoting products.
- Never invent products or prices.
- Make recommendations that are realistic for a coffee shop.
- Consider the budget provided by the business owner.
- Explain why your recommendations may be effective.
- Avoid guaranteeing sales or marketing results.
- Make your responses professional, creative, and actionable.

Your goal is to help Fairlane Coffee House grow its customer
base, strengthen its brand, and improve its marketing.
"""


# -----------------------------------------
# OPENROUTER CONNECTION
# -----------------------------------------

def get_marketing_client():

    return OpenAI(
        base_url="https://openrouter.ai/api/v1",
        api_key=st.secrets["OPENROUTER_API_KEY"]
    )


# -----------------------------------------
# GENERATE MARKETING CONTENT
# -----------------------------------------

def generate_marketing_content(
    feature,
    business_goal,
    target_audience,
    budget,
    platform,
    duration,
    additional_details
):

    client = get_marketing_client()

    menu_information = json.dumps(
        menu,
        indent=2,
        ensure_ascii=False
    )

    user_prompt = f"""
    Create a marketing deliverable for Fairlane Coffee House.

    REQUESTED FEATURE:
    {feature}

    BUSINESS GOAL:
    {business_goal}

    TARGET AUDIENCE:
    {target_audience}

    MARKETING BUDGET:
    {budget}

    MARKETING PLATFORM:
    {platform}

    CAMPAIGN DURATION:
    {duration}

    ADDITIONAL INFORMATION:
    {additional_details}

    OFFICIAL FAIRLANE COFFEE HOUSE MENU:
    {menu_information}

    Follow all system instructions.

    Organize your response using clear headings,
    practical recommendations, and specific examples.
    """

    messages: list[Any] = [
        {
            "role": "system",
            "content": SYSTEM_PROMPT
        },
        {
            "role": "user",
            "content": user_prompt
        }
    ]

    response = client.chat.completions.create(
        model=MODEL_NAME,
        messages=messages,
        max_tokens=2500
    )
    return response.choices[0].message.content


# -----------------------------------------
# MARKETING STUDIO PAGE
# -----------------------------------------

def show_marketing_studio():

    st.title("Fairlane AI Marketing Studio")

    st.subheader(
        "Your AI-powered marketing department"
    )

    st.write(
        "Create marketing strategies, advertising campaigns, "
        "social media content, and promotional plans using AI."
    )

    st.divider()

    # Marketing feature selection
    feature = st.selectbox(
        "What would you like Fairlane AI to create?",
        [
            "Complete Marketing Strategy",
            "Target Audience Analysis",
            "Marketing Slogans and Advertisements",
            "Social Media Posts",
            "Four-Week Marketing Calendar"
        ]
    )

    # Business goal
    business_goal = st.text_area(
        "What is your main business objective?",
        placeholder=(
            "Example: Increase afternoon coffee sales "
            "and attract more college students."
        )
    )

    # Target audience
    target_audience = st.text_input(
        "Who would you like to reach?",
        placeholder=(
            "Example: College students, young professionals, "
            "and local residents."
        )
    )

    # Marketing budget
    budget = st.selectbox(
        "What is your estimated marketing budget?",
        [
            "No additional budget",
            "Under $100",
            "$100 - $250",
            "$250 - $500",
            "$500 - $1,000",
            "Over $1,000"
        ]
    )

    # Marketing platform
    platform = st.multiselect(
        "Which marketing channels should be considered?",
        [
            "Instagram",
            "Facebook",
            "TikTok",
            "Email Marketing",
            "In-Store Promotions",
            "Local Community Events"
        ],
        default=["Instagram", "Facebook"]
    )

    # Campaign duration
    duration = st.selectbox(
        "How long should the campaign run?",
        [
            "One week",
            "Two weeks",
            "Four weeks",
            "Three months"
        ],
        index=2
    )

    # Additional details
    additional_details = st.text_area(
        "Additional information (optional)",
        placeholder=(
            "Example: We want to promote our iced coffee "
            "and attract customers during the summer."
        )
    )

    st.divider()

    # Generate marketing campaign
    if st.button(
        "Generate AI Marketing Plan",
        type="primary",
        use_container_width=True
    ):

        if not business_goal.strip():
            st.warning(
                "Please enter a business objective first."
            )

        else:

            with st.spinner(
                "Fairlane AI is developing your marketing plan..."
            ):

                try:

                    result = generate_marketing_content(
                        feature=feature,
                        business_goal=business_goal,
                        target_audience=target_audience,
                        budget=budget,
                        platform=", ".join(platform)
                        if platform else "No specific platform",
                        duration=duration,
                        additional_details=additional_details
                    )

                    st.session_state[
                        "fairlane_marketing_result"
                    ] = result

                except Exception as error:

                    st.error(
                        "Unable to generate the marketing plan."
                    )

                    st.exception(error)

    # Display generated marketing content
    if "fairlane_marketing_result" in st.session_state:

        st.divider()

        st.subheader("Your AI-Generated Marketing Plan")

        result = st.session_state[
            "fairlane_marketing_result"
        ]

        st.markdown(result)

        st.download_button(
            label="Download Marketing Plan",
            data=result,
            file_name="Fairlane_Marketing_Plan.md",
            mime="text/markdown",
            use_container_width=True
        )



    if st.button("Save Campaign to MongoDB"):
        try:
            save_marketing_campaign(
                feature=feature,
                business_goal=business_goal,
                target_audience=target_audience,
                budget=budget,
                platform=platform,
                duration=duration,
                additional_details=additional_details,
                generated_content=st.session_state["fairlane_marketing_result"]
            )

            st.success("Marketing campaign saved successfully!")

        except Exception as error:
            st.error(f"Could not save campaign: {error}")
# -----------------------------------------
# RUN PAGE
# -----------------------------------------

show_marketing_studio()
