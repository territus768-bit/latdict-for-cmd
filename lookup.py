import sqlite3

def lookup (key: str) -> None:
    con = sqlite3.connect("perseus-latin.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    res = cur.execute("""SELECT * FROM entries
                        WHERE word == ?""", (key,))
    entries = res.fetchall()

    for entry in entries:
        print([x for x in entry])
        senses = find_senses(entry["id"], cur)
        for sense in senses.items():
            print(f"{sense[0]}: {sense[1]}")


def find_senses(ID: str, cur: Cursor) -> dict:
    res = cur.execute("""SELECT n, text FROM senses
                      WHERE word_id == ?""", (ID,))
    senses = res.fetchall()
    
    result = {}
    for sense in senses:
        result[sense["n"]] = sense["text"]

    return result



lookup("abacus")
