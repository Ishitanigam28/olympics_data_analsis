import mysql.connector

def create_tables():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="Ishita@2812",
        database="sports_db"
    )
    cursor = conn.cursor()

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS athlete (
        athlete_id INT PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        nationality CHAR(10) NOT NULL,
        sex VARCHAR(20),
        dob DATE,
        sport VARCHAR(50) NOT NULL,
        gold INT DEFAULT 0,
        silver INT DEFAULT 0,
        bronze INT DEFAULT 0
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS countries (
        country_code CHAR(10) PRIMARY KEY,
        country_name VARCHAR(100) NOT NULL,
        population BIGINT UNSIGNED,
        gdp_per_capita DECIMAL(12,2)
    );
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS events (
        id INT PRIMARY KEY,
        sports VARCHAR(100) NOT NULL,
        discipline VARCHAR(150),
        name VARCHAR(255) NOT NULL,
        sex CHAR(1),
        venues VARCHAR(255),
        event_date DATE,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """)

    conn.commit()
    cursor.close()
    conn.close()
    print("✔ Tables created successfully!")

if __name__ == "__main__":
    create_tables()