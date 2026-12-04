import mariadb
from mariadb import Error

connection = None
cursor = None
try:
    connection = mariadb.connect(
        host = "localhost",
        user = "",
        password = "",
        database = "TempDB"
    )

    print("Connected Successfully")
    cursor = connection.cursor()

    # newdb = "Create database TempDB"
    # newdb = """
    # Create table Rockets (
    #     Rocket_ID int primary key auto_increment,
    #     Rocket_Name Varchar(255),
    #     Manufacturer Varchar(255),
    #     Country VARCHAR(50),
    #     Height FLOAT,
    #     Payload_Capacity FLOAT,
    #     Launch_Cost BIGINT,
    #     Successful_Launches INT,
    #     Failed_Launches INT,
    #     Reusable BOOLEAN
    #     )"""
#     newdb = """
# INSERT INTO Rockets
# (Rocket_Name, Manufacturer, Country, Height, Payload_Capacity,
#  Launch_Cost, Successful_Launches, Failed_Launches, Reusable)
# VALUES
# ('Falcon 9', 'SpaceX', 'USA', 70, 22800, 67000000, 400, 5, TRUE),
# ('Falcon Heavy', 'SpaceX', 'USA', 70, 63800, 97000000, 11, 0, TRUE),
# ('Starship', 'SpaceX', 'USA', 121, 150000, 100000000, 5, 4, TRUE),
# ('Saturn V', 'NASA', 'USA', 110.6, 140000, 185000000, 13, 0, FALSE),
# ('PSLV', 'ISRO', 'India', 44.4, 3800, 15000000, 59, 2, FALSE),
# ('GSLV Mk III', 'ISRO', 'India', 43.4, 10000, 50000000, 7, 1, FALSE),
# ('Ariane 5', 'Arianespace', 'Europe', 53, 20000, 165000000, 111, 5, FALSE),
# ('Electron', 'Rocket Lab', 'New Zealand', 18, 300, 7500000, 50, 2, FALSE),
# ('New Shepard', 'Blue Origin', 'USA', 18, 0, 10000000, 25, 1, TRUE),
# ('Long March 5', 'CASC', 'China', 57, 25000, 150000000, 12, 1, FALSE)
# """
    # newdb = "Select * from Rockets"
    # newdb = "Drop table Rockets"
    newdb = "drop database TempDB"
    cursor.execute(newdb)

    # result = cursor.fetchall()

    # for row in result:
    #     print(row)

    connection.commit()
except Error as e:
    print("Error Occurred:",e)

finally:
    if cursor is not None:
        cursor.close()

    if connection is not None:
        connection.close()

    print("Maria Connection is closed")

