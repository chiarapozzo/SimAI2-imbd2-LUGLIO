from database.DB_connect import DBConnect
from model.Movie import Movie


class DAO():
    def __init__(self):
        pass

    @staticmethod
    def getGenres():
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct genre 
                    from genre """

        cursor.execute(query)

        for row in cursor:
            results.append(row["genre"])

        cursor.close()
        conn.close()
        return results

    @staticmethod
    def getAllNodes(genre, duration):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select distinct m.*
                from genre g , movie m 
                where m.id = g.movie_id 
                and g.genre = %s
                and m.duration >= %s """

        cursor.execute(query, (genre, duration))

        for row in cursor:
            results.append(Movie(**row))

        cursor.close()
        conn.close()
        return results


    @staticmethod
    def getAllEdges(genre, duration):
        conn = DBConnect.get_connection()

        results = []

        cursor = conn.cursor(dictionary=True)
        query = """select m1.id as id1, m2.id as id2, COUNT(dm1.name_id) as peso
                    from director_mapping dm1, director_mapping dm2, movie m1, movie m2, genre g1, genre g2
                    where m1.id = dm1.movie_id and m2.id = dm2.movie_id 
                    and m1.id = g1.movie_id and m2.id = g2.movie_id 
                    and g1.genre = %s and g2.genre = %s
                    and m1.duration >= %s and m2.duration >= %s
                    and dm1.name_id = dm2.name_id 
                    and m1.id < m2.id 
                    group by m1.id, m2.id 
                    """

        cursor.execute(query, (genre, genre, duration, duration))

        for row in cursor:
            results.append((row["id1"], row["id2"], row["peso"]))

        cursor.close()
        conn.close()
        return results
