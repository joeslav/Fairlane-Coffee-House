import streamlit as st
from pymongo import MongoClient
from pymongo.database import Database


@st.cache_resource
def get_database() -> Database:
    mongo_uri = st.secrets["MONGO_URI"]
    database_name = st.secrets["MONGO_DATABASE"]

    client = MongoClient(mongo_uri)
    client.admin.command("ping")

    return client[database_name]

def get_users_collection():
    db = get_database()
    users = db["users"]
    users.create_index("email", unique=True)
    return users
