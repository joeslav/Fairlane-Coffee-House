from typing import Any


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
