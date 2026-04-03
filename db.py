import mysql.connector
import os
from dotenv import load_dotenv

load_dotenv()

HOSTNAME = os.getenv("HOSTNAME")
USER = os.getenv("USER")
PASSWORD = os.getenv("PASSWORD")
DATABASE = os.getenv("DATABASE")

try:
    db = mysql.connector.connect(user=USER,database=DATABASE,password=PASSWORD,host=HOSTNAME)
    print("Conexão realizada com sucesso")
# except Exception as erro:
except ValueError as erro:    
    print("erro: " + erro)