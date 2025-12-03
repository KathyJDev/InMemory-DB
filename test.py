from inmemorydb import InMemoryDB

if __name__ == "__main__":
    db = InMemoryDB()
    print(db.get("A")) # returns None

    try:
        db.put("A", 5) # raises Exception
    except Exception as e:
        print(e)

    db.begin_transaction()
    db.put("A", 5)
    print(db.get("A")) # returns None
    db.put("A", 6)
    db.commit()
    print(db.get("A")) # returns 6

    try:
        db.commit() # raises Exception
    except Exception as e:
        print(e)

    try:
        db.rollback() # raises Exception
    except Exception as e:
        print(e)
        
    print(db.get("B")) # returns None
    db.begin_transaction()
    db.put("B", 10)
    db.rollback()
    print(db.get("B")) # returns None