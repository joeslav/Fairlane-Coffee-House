import streamlit as st
from datetime import datetime
from typing import Any
import sqlite3
# Page settings
st.set_page_config(
    page_title="Fairlane Coffee House",
    page_icon="☕",
    layout="wide"
)


# Connect to the comments database
def initialize_database():
    connection = sqlite3.connect("fairlane_comments.db")

    connection.execute("""
        CREATE TABLE IF NOT EXISTS comments (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            comment TEXT NOT NULL,
            submitted_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    connection.commit()
    connection.close()


# Create the database if it does not already exist
initialize_database()




# MENU DATA
menu: dict[str, list[dict[str, Any]]] = {

    "Coffee": [

        {
            "Product Name": "Espresso",
            "Description": "Two shots of our signature espresso blend.",
            "Flavor": "Strong, Bold, Refreshing",
            "Size": "Double shots, or 3oz",
            "Calorie": 2.7,
            "Price": 3
        },

        {
            "Product Name": "Espresso Macchiato",
            "Description": "A traditional macchiato - two shots of our signature espresso blend topped with a spoonful of foamed milk.",
            "Flavor": "Strong and milky",
            "Size": "4 oz",
            "Calorie": 15,
            "Price": 3.5
        },

        {
            "Product Name": "Cortado",
            "Description": "Equal parts espresso (two shots) and steamed milk.",
            "Flavor": "Strong and milky",
            "Size": "4 oz",
            "Calorie": 15,
            "Price": 3.75
        },

        {
            "Product Name": "Cappuccino",
            "Description": "Equal parts espresso (two shots), steamed milk, and milk foam.",
            "Flavor": "Moderately strong. Balanced and rich flavor with a velvety texture.",
            "Size": "6 oz",
            "Calorie": 150,
            "Price": 4.25
        },

        {
            "Product Name": "Latte",
            "Description": "Two shots of espresso, steamed milk, and a thin layer of milk foam on top.",
            "Flavor": "Mild. Milky and creamy, sweet.",
            "Size": "12 oz",
            "Calorie": 300,
            "Price": 4.75
        },

        {
            "Product Name": "Americano",
            "Description": "Two shots of espresso pulled over 6oz of hot water.",
            "Flavor": "Moderately Strong",
            "Size": "8 oz",
            "Calorie": 10,
            "Price": 3.25
        },

        {
            "Product Name": "Affogato",
            "Description": "Scoops of Guernsey vanilla ice cream with two shots of our signature espresso pulled on top. Creamy, sweet, and rich.",
            "Flavor": "",
            "Size": "",
            "Calorie": 240,
            "Price": 5.25
        },

        {
            "Product Name": "Iced Coffee",
            "Description": "Our Compass Blend coffee brewed over ice and served over fresh ice. Bright, strong and refreshing.",
            "Flavor": "Strong, bright, and refreshing",
            "Size": ["Small (8 oz)", "Medium (12 oz)", "Large (16 oz)"],
            "Calorie": [10, 15, 20],
            "Price": [3.75, 4.25, 4.75]
        },

        {
            "Product Name": "Regular Coffee",
            "Description": "Freshly brewed from beans that have been carefully selected, roasted and ground.",
            "Flavor": "Strong and refreshing",
            "Size": ["Small (8 oz)", "Medium (12 oz)", "Large (16 oz)"],
            "Calorie": [10, 15, 20],
            "Price": [3.25, 3.75, 4.25]
        }

    ],

    "Boba Tea": [

        {
            "Product Name": "Boba Tea",
            "Description": "Blending tea with milk, fruit and fruit juices, then adding tasty tapioca pearls.",
            "Flavor": [
                "Banana",
                "Blue Berry",
                "Peach",
                "Mango",
                "Passion Fruit",
                "Strawberry"
            ],
            "Size": [
                "Small (8 oz)",
                "Medium (12 oz)",
                "Large (16 oz)"
            ],
            "Calorie": [250, 375, 500],
            "Price": [3.5, 4, 4.5]
        }

    ],

    "Desserts": [

        {
            "Product Name": "Donut",
            "Description": "",
            "Calorie": 298,
            "Price": 2
        },

        {
            "Product Name": "Cupcake",
            "Description": "",
            "Calorie": 210,
            "Price": 2.25
        },

        {
            "Product Name": "Brownie",
            "Description": "",
            "Calorie": 200,
            "Price": 2
        },

        {
            "Product Name": "Muffin",
            "Description": "",
            "Calorie": 467,
            "Price": 4.5
        },

        {
            "Product Name": "Cookie",
            "Description": "",
            "Calorie": 242,
            "Price": 2.5
        }

    ]

}



# Website title
st.title("☕ Fairlane Coffee House")
st.caption("Coffee. Innovation. Community.")

st.divider()

# Create five navigation tabs
tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "About Us",
    "Business Hours",
    "Menu",
    "Purchase",
    "Contact Us"
])

# ABOUT US TAB
with tab1:
    st.header("About Us")

    st.write("""
    Fairlane Coffee House is poised to revolutionize the cafeteria
    industry with its innovative approach and intelligent services.

    We are dedicated to crafting the finest coffees tailored to
    individual preferences while utilizing cutting-edge AI
    technologies to revolutionize brewing and serving methods.

    Our commitment extends beyond offering exceptional products;
    we strive to create a dynamic and socially energized environment
    where customers feel connected and inspired.

    In addition, we place special emphasis on sustainability,
    endeavoring to minimize waste and reduce our carbon footprint,
    thus contributing to a healthier planet for future generations.
    """)

    st.divider()

    st.header("Our Location")

    st.write("""
    **Fairlane Coffee House**

    19000 Hubbard Drive

    Fairlane Center South

    Dearborn, MI 48126
    """)

# BUSINESS HOURS TAB
with tab2:
    # BUSINESS HOURS TAB
    with tab2:

        st.header("Our Business Hours")

        # 1. Store business hours in a list
        business_hours = [
            ("Monday", "07:00am", "07:00pm"),
            ("Tuesday", "07:00am", "07:00pm"),
            ("Wednesday", "07:00am", "05:00pm"),
            ("Thursday", "07:00am", "07:00pm"),
            ("Friday", "07:00am", "10:00pm"),
            ("Saturday", "10:00am", "10:00pm"),
            ("Sunday", "10:00am", "10:00pm")
        ]

        # 2. Display complete business hours
        st.subheader("Weekly Schedule")

        for day, opening, closing in business_hours:
            st.write(f"**{day}:** {opening} - {closing}")

        st.divider()

        # 3. Identify today's business hours
        now = datetime.now()

        today = now.strftime("%A")
        # Get the exact current time
        exact_time = now.strftime("%I:%M:%S %p")

        st.subheader("Current Date & Time")
        st.write(f"**Current Time:** {exact_time}")

        today_hours = next(
            (opening, closing)
            for day, opening, closing in business_hours
            if day == today
        )

        opening_time, closing_time = today_hours

        st.subheader("Today's Business Hours")

        st.write(f"**{today}:** {opening_time} - {closing_time}")

        # 4. Check whether the business is currently open
        current_time = now.time()

        opening = datetime.strptime(
            opening_time, "%I:%M%p"
        ).time()

        closing = datetime.strptime(
            closing_time, "%I:%M%p"
        ).time()

        if opening <= current_time < closing:
            st.success("Are we currently open? Yes!")
        else:
            st.error("Are we currently open? No.")

# MENU TAB
with tab3:

    st.header("Fairlane Coffee House Menu")
    st.write("Explore our selection of coffees, boba teas, and desserts!")

    # Initialize shopping cart
    if "cart" not in st.session_state:
        st.session_state.cart = []

    # Select menu category
    category = st.selectbox(
        "Choose a Menu Category",
        options=list(menu.keys()),
        key="menu_category"
    )

    st.divider()

    # Function to retrieve price and calorie values
    def get_size_value(value: Any, index: int) -> Any:
        if isinstance(value, list):
            if 0 <= index < len(value):
                return value[index]
            return None

        return value

    # Display products
    for index, item in enumerate(menu[category]):

        product_name = item.get("Product Name", "Unnamed Product")

        with st.expander(product_name, expanded=True):

            # Description
            description = item.get("Description", "")

            if description:
                st.write(description)

            # FLAVOR SELECTION
            flavor = item.get("Flavor")
            selected_flavor = None

            if isinstance(flavor, list) and len(flavor) > 0:

                selected_flavor = st.selectbox(
                    "Choose Flavor",
                    options=flavor,
                    key=f"flavor_{category}_{index}"
                )

            elif isinstance(flavor, str) and flavor.strip():

                st.write(f"**Flavor:** {flavor}")

            # SIZE SELECTION
            size = item.get("Size")
            selected_size = None
            size_index = 0

            if isinstance(size, list) and len(size) > 0:

                selected_size = st.selectbox(
                    "Choose Size",
                    options=size,
                    key=f"size_{category}_{index}"
                )

                size_index = size.index(selected_size)

            elif isinstance(size, str) and size.strip():

                selected_size = size
                st.write(f"**Size:** {selected_size}")

            # PRICE
            price_value = item.get("Price")

            selected_price = get_size_value(
                price_value, size_index
            )

            if not isinstance(selected_price, (int, float)):
                st.error("Price information is missing or invalid.")
                continue

            # CALORIES
            calorie_value = item.get("Calorie")

            selected_calories = get_size_value(
                calorie_value, size_index
            )

            if selected_calories is None:
                selected_calories = "Not available"

            # Validate list lengths
            if isinstance(price_value, list):
                if not isinstance(size, list) or len(price_value) != len(size):
                    st.error("Price options do not match the available sizes.")
                    continue

            if isinstance(calorie_value, list):
                if not isinstance(size, list) or len(calorie_value) != len(size):
                    st.warning("Calorie information does not match the available sizes.")

            # Display product information
            st.write(f"**Calories:** {selected_calories}")
            st.write(f"**Price:** ${selected_price:.2f}")

            # QUANTITY
            quantity = st.number_input(
                "Quantity",
                min_value=1,
                max_value=20,
                value=1,
                step=1,
                key=f"quantity_{category}_{index}"
            )

            # ADD TO ORDER
            if st.button(
                "Add to Order",
                key=f"add_{category}_{index}"
            ):

                order_item = {
                    "Category": category,
                    "Product": product_name,
                    "Flavor": selected_flavor,
                    "Size": selected_size,
                    "Calories": selected_calories,
                    "Price": selected_price,
                    "Quantity": quantity,
                    "Total": selected_price * quantity
                }

                st.session_state.cart.append(order_item)

                st.success(
                    f"{quantity} x {product_name} added to your order!"
                )

# PURCHASE TAB
with tab4:
    with tab4:
        st.header("🛒 Your Purchase")
        st.write("Review your selections before completing your order.")

        # Make sure the shopping cart exists
        if "cart" not in st.session_state:
            st.session_state.cart = []

        cart = st.session_state.cart

        if not cart:
            st.info("Your shopping cart is currently empty.")
            st.write("Visit the Menu tab to add coffee, boba tea, and desserts!")
        else:
            st.subheader("Order Summary")

            subtotal = 0.0

            # Display each item in the shopping cart
            for cart_number, order_item in enumerate(list(cart)):
                product_name = order_item.get("Product", "Unknown Product")
                category = order_item.get("Category", "")
                quantity = order_item.get("Quantity", 1)
                price = float(order_item.get("Price", 0))
                total = float(order_item.get("Total", price * quantity))

                subtotal += total

                with st.container(border=True):
                    col1, col2, col3 = st.columns([3, 1, 1])

                    with col1:
                        st.write(f"**{product_name}**")
                        if category:
                            st.caption(category)

                        flavor = order_item.get("Flavor")
                        size = order_item.get("Size")

                        if flavor:
                            st.write(f"Flavor: {flavor}")
                        if size:
                            st.write(f"Size: {size}")

                    with col2:
                        st.write(f"Quantity: {quantity}")
                        st.write(f"Unit Price: ${price:.2f}")

                    with col3:
                        st.write(f"**${total:.2f}**")

                        if st.button(
                                "Remove",
                                key=f"remove_item_{cart_number}"
                        ):
                            st.session_state.cart.pop(cart_number)
                            st.rerun()

            st.divider()

            # Calculate order total
            st.subheader("Order Total")

            st.write(f"**Subtotal: ${subtotal:.2f}**")
            st.write("Taxes and payment are not included in this demonstration.")

            st.metric(
                label="Total Order Cost",
                value=f"${subtotal:.2f}"
            )

            st.divider()

            col1, col2 = st.columns(2)

            with col1:
                if st.button("Clear Entire Order", use_container_width=True):
                    st.session_state.cart.clear()
                    st.rerun()

            with col2:
                if st.button("Confirm Order", use_container_width=True):
                    st.success(
                        st.success(
                        "Your order has been successfully processed. "
                        "Thank you for your business."
)
                    )

# CONTACT US TAB
with tab5:
    st.header("Contact Us")

    st.write(
        "Should you experience any issue with our products or services, "
        "please contact us by emailing us at "
        "[fairlanecoffeehouse@gmail.com](mailto:fairlanecoffeehouse@gmail.com)."
    )

    st.write("You can also leave your comments here:")

    st.divider()

    # Customer comment form
    with st.form("customer_comment_form", clear_on_submit=True):

        customer_name = st.text_input(
            "Your Name (Optional)",
            placeholder="Enter your name"
        )

        customer_comment = st.text_area(
            "Your Comments",
            placeholder="Please share your feedback with us...",
            height=150
        )

        submitted = st.form_submit_button(
            "Submit Comment",
            use_container_width=True
        )

        if submitted:
            customer_name = customer_name or ""
            customer_comment = customer_comment or ""

            if customer_comment.strip():

                connection = sqlite3.connect("fairlane_comments.db")

                connection.execute(
                    """
                    INSERT INTO comments (customer_name, comment)
                    VALUES (?, ?)
                    """,
                    (customer_name.strip(), customer_comment.strip())
                )

                connection.commit()
                connection.close()

                st.success(
                    "Thank you! Your comment has been successfully submitted."
                )

            else:
                st.error("Please enter a comment before submitting.")
