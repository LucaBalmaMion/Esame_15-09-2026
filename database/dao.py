from database.DB_connect import DBConnect
from model.airport import Airport
from model.state import State

class DAO:
    def __init__(self):
        pass

    @staticmethod
    def get_all_airports():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT * from airports a order by a.AIRPORT asc"""

        cursor.execute(query)

        for row in cursor:
            result.append(Airport(**row))

        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_states():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT a.STATE as nome, COUNT(f.ID) as numero_voli_partiti
                   FROM airports a , flights f 
                   WHERE a.ID = f.ORIGIN_AIRPORT_ID 
                   GROUP BY a.STATE"""

        cursor.execute(query)

        for row in cursor:
            result.append(State(**row))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_all_connections():
        conn = DBConnect.get_connection()

        result = []

        cursor = conn.cursor(dictionary=True)
        query = """SELECT a1.STATE as stato_partenza , a2.STATE as stato_arrivo , COUNT(f.ID ) as numero_voli
                    FROM flights f, airports a1, airports a2 
                    WHERE f.ORIGIN_AIRPORT_ID  = a1.ID and f.DESTINATION_AIRPORT_ID = a2.id and a1.STATE <> a2.STATE
                    GROUP BY a1.STATE  , a2.STATE """

        cursor.execute(query)

        for row in cursor:
            result.append(row)
        cursor.close()
        conn.close()
        return result

