from database import connect

def create_tables():
    connection = connect()
    connection.execute("drop table if exists posts")
    connection.execute("drop table if exists users")
    connection.execute("""
    create table users (
        id integer primary key,
        username text unique not null
    )
    """)
    connection.execute("""
    create table posts (
        id integer primary key,
        description text check(length(description)<1000),
        author integer not null references users(id),
        create_datetime text default current_timestamp
    )
    """)

def insert_test_data():
    users = [
        ('Alex',),
        ('Mike',),
        ('Joe',),
        ('Mary',),
        ('Steve',),
    ]
    connection = connect()
    connection.executemany("""
        insert into users (username)
        values 
        (?)
    """, users)
    posts = [
        (2, "Моя поездка в Альпы"),
        (3, "Мой кот на даче"),
        (4, "Цветы"),
    ]
    connection.executemany("""
        insert into posts (author, description)
        values
        (?,?)
    """, posts)
    connection.commit()
    connection.close()
    

if __name__ == "__main__":
    create_tables()
    insert_test_data()