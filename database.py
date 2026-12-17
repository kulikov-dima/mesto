import sqlite3
def connect() -> sqlite3.Connection:
    connection = sqlite3.connect("mesto.db")
    connection.row_factory = sqlite3.Row
    connection.execute("pragma foreign_keys = on")
    return connection

def get_posts() -> list[sqlite3.Row]:
    connection = connect()
    cursor = connection.execute(
        """
        select username, description, create_datetime
        from posts
        join users
        on posts.author = users.id
        order by create_datetime desc
        """
    )
    result = cursor.fetchall()
    connection.close()
    return result

def get_users() -> list[sqlite3.Row]:
    connection = connect()
    cursor = connection.execute(
        """
        select id, username
        from users
        order by id
        """
    )
    result = cursor.fetchall()
    connection.close()
    return result

if __name__ == "__main__":
    posts = get_posts()
    for post in posts:
        print(post["username"], post["description"], post["create_datetime"])
    print()
    users = get_users()
    for user in users:
        print(user["id"], user["username"])

    