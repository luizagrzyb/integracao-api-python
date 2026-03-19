import requests #para pegar dados da internet
import sqlite3  #para criação de banco de dados 

url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url)
dados = response.json()

conn = sqlite3.connect("usuarios.db")   #conexão com o banco
cursor = conn.cursor()                  #executa comandos sql 

cursor.execute(
    """
    CREATE TABLE IF NOT EXISTS usuarios 
    (
                id       INTEGER           PRIMARY KEY,
                nome     TEXT,
                email    TEXT,
                cidade   TEXT
    )
    """
)

for user in dados:
    nome = user["name"]
    email = user["email"]
    cidade = user["address"]["city"]

    cursor.execute( #envia sql para banco 
        """
        INSERT INTO usuarios    (nome, email, cidade)
        VALUES                  (?, ?, ?)
        """, (nome, email, cidade) # "?" == placeholds; evita sql injection; torna código mais seguro (entende como dado, não como código)
    )

conn.commit()
conn.close()

