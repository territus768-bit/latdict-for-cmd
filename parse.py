from lxml import etree
import requests
import sqlite3

def store_entry_in_db(entry: Element, cur: Cursor):
    """stores relevant information in an entryFree element into the db"""
    #These are the data fields for the entries table
    entry_id = entry.get("id")
    entry_type = entry.get("type")
    entry_word = entry.get("key")
    entry_word = entry_word.rstrip("0123456789") if entry_word else entry_word
    orth = ""
    gender = ""

    for child in entry:
        if child.tag == "gen":
            gender = child.text
        elif child.tag == "orth": #WARNING: YOU ARE STILL NOT DONE GETTING ALL THE ORHTS
            orth = orth + f" | {child.text}"

    senses = parse_senses(entry, cur)
    
    #errors = []
    #if entry_id in ["", None]:
    #    errors.append("Missing id")
    #if entry_type in ["", None]:
    #    errors.append("Missing type")
    
    #if entry_word in ["", None]:
    #    errors.append("Missing word")

    #if orth_text in ["", None]:
    #    errors.append("Missing orth")

    #if gender in ["", None]:
    #    errors.append("Missing gender")
    #These tests aren't really necessary cuz the only words with "errors" are non-nouns or adjectives that are missing a gender.

    #print(errors)
    cur.execute("""INSERT INTO entries
                (id, type, word, orth, gen)
                VALUES(?,?,?,?,?)""",
                (entry_id, entry_type, entry_word, orth, gender,)) 
                
    for key in senses:
        cur.execute("""INSERT INTO senses
                    (word_id, n, text)
                    VALUES(?,?,?)""",
                    (entry_id, key, senses.get(key),))

def parse_senses(entry: Element, cur: Cursor) -> dict:
    """returns a dictionary with the senses contained in the entryFree element"""
    senses = {}
    for child in entry:
        if child.tag == "sense":
            N = child.get("n")
            if N in senses:
                senses[N] = senses[N] + " " + get_sense_text(child, "")
            else:
                senses[N] = get_sense_text(child, "")
    return senses
 
def get_sense_text(node: Element, text: str) -> str:
    """returns all the text stored in a sense element and all its sub-elements"""
    text += node.text or ""
    for child in node:
        text = get_sense_text(child, text) 
        text += child.tail or ""
    return text
        
#make sure to study how to write this for yourself
parser = etree.XMLParser(
    load_dtd=True,
    resolve_entities=True,
    no_network=False
)

con = sqlite3.connect("perseus-latin.db")
con.execute("PRAGMA foreign_keys = ON")
cur = con.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS entries 
            (id TEXT PRIMARY KEY,
            type TEXT,
            word TEXT,
            orth TEXT,
            gen TEXT)""")
cur.execute("""CREATE TABLE IF NOT EXISTS senses
            (word_id TEXT,
            n TEXT,
            text TEXT,
            FOREIGN KEY(word_id) REFERENCES entries(id))""")

tree = etree.parse("lat.ls.perseus-eng1.xml", parser)

for entry in tree.iter("entryFree"):
    store_entry_in_db(entry, cur)

con.commit()
