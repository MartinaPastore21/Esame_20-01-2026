from database.DB_connect import DBConnect
from model.artist import Artist
from dataclasses import dataclass


@dataclass
class Connection:
    artist1: Artist
    artist2: Artist
    n_genres: int


class DAO:

    @staticmethod
    def get_all_artists():
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT *
            FROM artist a
        """
        cursor.execute(query)
        for row in cursor:
            result.append(Artist(id=row['id'], name=row['name']))
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_artists_with_min_albums(min_albums, artists_dictionary):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT al.artist_id
            FROM album al
            GROUP BY al.artist_id
            HAVING COUNT(*) >= %s
        """
        cursor.execute(query, (min_albums,))
        for row in cursor:
            artist = artists_dictionary[row['artist_id']]
            result.append(artist)
        cursor.close()
        conn.close()
        return result

    @staticmethod
    def get_edges(artists_dictionary):
        conn = DBConnect.get_connection()
        result = []
        cursor = conn.cursor(dictionary=True)
        query = """
            SELECT al1.artist_id AS artist_id1,
                   al2.artist_id AS artist_id2,
                   COUNT(DISTINCT t1.genre_id) AS n_genres
            FROM album al1, track t1, album al2, track t2
            WHERE t1.album_id = al1.id
              AND t2.album_id = al2.id
              AND t1.genre_id = t2.genre_id
              AND al1.artist_id < al2.artist_id
            GROUP BY al1.artist_id, al2.artist_id
        """
        cursor.execute(query)
        for row in cursor:
            artist1 = artists_dictionary[row['artist_id1']]
            artist2 = artists_dictionary[row['artist_id2']]
            result.append(Connection(artist1, artist2, row['n_genres']))
        cursor.close()
        conn.close()
        return result