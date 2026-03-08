import sqlite3

def init():
    conn = sqlite3.connect('ecotrack.db')
    with open('database.sql') as f:
        conn.executescript(f.read())

    cur = conn.cursor()
    # testdata
    cur.execute("INSERT INTO Stores (Name, City) VALUES ('Ica Kvantum', 'Lund'), ('Coop', 'Malmö')")
    cur.execute("INSERT INTO Products (Name, Category) VALUES ('Frallor 4st', 'Bageri'), ('Yogurt', 'Mejeri')")
    cur.execute("INSERT INTO Users (Name) VALUES ('Test-Användare')")
    cur.execute("INSERT INTO Offers (StoreID, ProductID, DiscountPrice) VALUES (1, 1, 15.0), (2, 2, 12.0)")

    conn.commit()
    conn.close()
    print('Databasen är klar')

if __name__ == "__main__":
    init()