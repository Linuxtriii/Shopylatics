
import mysql.connector
import streamlit as st

def get_connection():
    return mysql.connector.connect(
        host="localhost",
        user="root",
        password="Tri@2003",
        database="shoplytics"
    )
