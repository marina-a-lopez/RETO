import os, psycopg
url = os.getenv("DATABASE_URL")
connection = psycopg.connect(url)
cur = connection.cursor()
print("BD conectada con éxito")

def createCharacters ():
    query = """CREATE TABLE IF NOT EXISTS characters (
id INTEGER PRIMARY KEY,
name TEXT,
status TEXT,
species TEXT,
type TEXT,
gender TEXT,
origin_name TEXT,
location_name TEXT,
image TEXT,
url TEXT,
created TIMESTAMPTZ
);"""
    cur.execute(query)
    print("creada")

createCharacters()

import requests

def insertCharacters():
    try:
        response = requests.get("https://rickandmortyapi.com/api/character")
        data = response.json()

        for char in data["results"]:
            query = """
                INSERT INTO characters (
                    id, name, status, type, gender, origin_name, location_name, image, url, created
                ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
                ON CONFLICT (id) DO NOTHING;
            """
            values = (
                char["id"],
                char["name"],
                char["status"],
                char["type"],
                char["gender"],
                char["origin"]["name"],
                char["location"]["name"],
                char["image"],
                char["url"],
                char["created"]
            )
            cur.execute(query, values)

        connection.commit()
        print("Personajes insertados correctamente")

    except Exception as e:
        print(" Error insertando personajes:", e)
        connection.rollback()  


def getCharacters ():
    query = "SELECT characters.name FROM characters"
    cur.execute(query)
    print("characters:",cur.fetchall())

getCharacters()



connection.commit()
cur.close()
connection.close()