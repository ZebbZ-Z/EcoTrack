import sqlite3

def get_conn():
    return sqlite3.connect('ecotrack.db')

def list_all_offers():
    # Query 1 & 2: Multirelation & Join
    conn = get_conn()
    cur = conn.cursor()
    sql = """
    select o.OfferID, p.Name as Item, s.Name as Store, o.DiscountPrice, s.City
    from Offers o
    join Stores s on o.StoreID = s.StoreID
    join Products p on o.ProductID = p.ProductID
    where o.Status = 'Available';
    """
    cur.execute(sql)
    print("\n Tillgängliga Erbjudanden")
    for r in cur.fetchall():
        print(f"ID: {r[0]} | Vara: {r[1]:<12} | Butik: {r[2]:<12} | Pris: {r[3]}kr | Stad: {r[4]}")
    conn.close()

def buy_item():
    # Query 3: Triggers
    offer_id = input("\nAnge ID på varan du vill rädda: ")
    user_id = 1     # Simulerad inloggad användare

    conn = get_conn()
    cur = conn.cursor()
    try:
        # Uppdatera status och lägg till transatktion
        cur.execute("update Offers set Status = 'sold' where OfferID = ?", (offer_id,))
        cur.execute("insert into Transactions (UserID, OfferID) values (?, ?)", (user_id, offer_id))
        conn.commit()
        print("Köp klart, trigger har lagt till 10 EcoPoint på ditt konto")
    except Exception as e:
        print("FEL:", e)
    conn.close()

def show_statistics():
    # Query 4: Aggregation & Grouping
    conn = get_conn()
    cur = conn.cursor()
    sql = """
    select p.Category, count(o.OfferID) as TotalOffers, avg(o.DiscountPrice) as AveragePrice
    from Products p
    join Offers o on p.ProductID = o.ProductID
    group by p.Category;
    """
    cur.execute(sql)
    print("\nStatestik per kategori")
    for r in cur.fetchall():
        print(f"Kategori: {r[0]:<10} | Antal erbjudanden: {r[1]} | Snittpris: {r[2]:.2f}kr")
    conn.close()

def show_leaderboard():
    # Query 5: Select flr att visa poäng (trigger)
    conn = get_conn()
    cur = conn.cursor()
    cur.execute("select Name, TotalEcoPoints from Users order by TotalEcoPoints desc")
    print("\nTopplista")
    for r in cur.fetchall():
        print(f"Användare {r[0]} | Poäng: {r[1]}")
    conn.close()

def main():
    while True:
        print("\n1. Se erbjudanden (JOIN)")
        print("2. Köp vara (Trigger)")
        print("3. Se statestik (Group by/Aggregation)")
        print("4. Se poäng topplista")
        print("0. Avsluta")
        val = input("Välj: ")

        if val == '1': list_all_offers()
        elif val == '2': buy_item()
        elif val == '3': show_statistics()
        elif val == '4': show_leaderboard()
        elif val == '0': break

if __name__ == "__main__":
    main()
