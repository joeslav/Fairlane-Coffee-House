
import streamlit as st

from auth_utils import register_user, authenticate_user


# -----------------------------------
# PAGE STYLING
# -----------------------------------

st.markdown("""
<style>
    .stApp {
        background-color: #F7F1E8;
    }

    .main-title {
        text-align: center;
        color: #4B2E23;
        font-size: 42px;
        font-weight: bold;
        margin-bottom: 5px;
    }

    .subtitle {
        text-align: center;
        color: #8B6B55;
        font-size: 17px;
        margin-bottom: 30px;
    }

    .stButton button {
        background-color: #6F4E37;
        color: white;
        border-radius: 8px;
        border: none;
        padding: 10px 20px;
        width: 100%;
    }

    .stButton button:hover {
        background-color: #4B2E23;
        color: white;
    }

    h1, h2, h3 {
        color: #4B2E23;
    }
</style>
""", unsafe_allow_html=True)


# -----------------------------------
# PAGE HEADER
# -----------------------------------

st.markdown(
    '<div class="main-title">Fairlane Coffee House</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Your favorite coffee, just a little closer.</div>',
    unsafe_allow_html=True
)


# -----------------------------------
# CHECK LOGIN STATUS
# -----------------------------------

if "logged_in" not in st.session_state:
    st.session_state["logged_in"] = False


# -----------------------------------
# LOGGED-IN VIEW
# -----------------------------------

if st.session_state["logged_in"]:

    name = st.session_state.get("user_name", "Customer")

    st.success(f"Welcome back, {name}!")

    st.write("You are successfully logged in.")

    if st.button("Log Out"):
        for key in [
            "logged_in",
            "user_email",
            "user_name",
            "user_role"
        ]:
            st.session_state.pop(key, None)

        st.rerun()


# -----------------------------------
# LOGIN AND SIGN-UP FORMS
# -----------------------------------

else:

    login_tab, signup_tab = st.tabs([
        "Login",
        "Create Account"
    ])

    # -----------------------------------
    # LOGIN TAB
    # -----------------------------------

    with login_tab:

        st.subheader("Welcome Back!")

        st.write("Log in to your Fairlane Coffee House account.")

        with st.form("login_form"):

            email = st.text_input(
                "Email Address",
                placeholder="Enter your email"
            )

            password = st.text_input(
                "Password",
                type="password",
                placeholder="Enter your password"
            )

            login_button = st.form_submit_button(
                "Login",
                use_container_width=True
            )

            if login_button:

                if not email.strip() or not password:
                    st.warning(
                        "Please enter your email and password."
                    )

                else:
                    user = authenticate_user(email, password)

                    if user:

                        st.session_state["logged_in"] = True

                        st.session_state["user_email"] = user["email"]

                        st.session_state["user_name"] = user["name"]

                        st.session_state["user_role"] = user.get(
                            "role", "customer"
                        )

                        st.success("Login successful!")

                        st.rerun()

                    else:
                        st.error(
                            "Incorrect email or password. "
                            "Please try again."
                        )

    # -----------------------------------
    # SIGN-UP TAB
    # -----------------------------------

    with signup_tab:

        st.subheader("Create Your Account")

        st.write("Join the Fairlane Coffee House community.")

        with st.form("signup_form"):

            name = st.text_input(
                "Full Name",
                placeholder="Enter your full name"
            )

            new_email = st.text_input(
                "Email Address",
                placeholder="Enter your email"
            )

            new_password = st.text_input(
                "Create Password",
                type="password",
                placeholder="At least 8 characters"
            )

            confirm_password = st.text_input(
                "Confirm Password",
                type="password",
                placeholder="Re-enter your password"
            )

            signup_button = st.form_submit_button(
                "Create Account",
                use_container_width=True
            )

            if signup_button:

                if not name.strip() or not new_email.strip():
                    st.warning(
                        "Please enter your name and email."
                    )

                elif not new_password or not confirm_password:
                    st.warning(
                        "Please enter and confirm your password."
                    )

                elif new_password != confirm_password:
                    st.error("Your passwords do not match.")

                else:
                    success, message = register_user(
                        name,
                        new_email,
                        new_password
                    )

                    if success:
                        st.success(message)
                        st.info(
                            "You can now log in using your new account."
                        )

                    else:
                        st.error(message)
