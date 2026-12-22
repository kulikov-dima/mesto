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

def get_post(post_id: int) -> sqlite3.Row | None:
    connection = connect()
    cursor = connection.execute(
        """
        select posts.*, username
        from posts
        join users
        on posts.author = users.id
        where posts.id = ?
        """,
        (post_id,)
    )
    result = cursor.fetchone()
    connection.close()
    return result

def get_user(user_id: int) -> sqlite3.Row | None:
    connection = connect()
    cursor = connection.execute(
        """
        select id, username
        from users
        where id = ?
        """,
        (user_id,)
    )
    result = cursor.fetchone()
    connection.close()
    return result

def get_user_posts(user_id: int) -> list[sqlite3.Row]:
    connection = connect()
    cursor = connection.execute(
        """
        select posts.*, username
        from posts
        join users
        on posts.author = users.id
        where author = ?
        order by create_datetime desc, posts.id desc
        """,
        (user_id,)
    )
    result = cursor.fetchall()
    connection.close()
    return result

def get_users() -> list[sqlite3.Row]:
    connection = connect()
    cursor = connection.execute(
        """
        select users.id, users.username, count(posts.id) as posts_count
        from users
        left join posts on posts.author = users.id
        group by users.id, users.username
        order by users.id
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
        print(user["id"], user["username"], user["posts_count"])
    print(dict(get_post(1)))
    print([dict(p) for p in get_user_posts(3)])
