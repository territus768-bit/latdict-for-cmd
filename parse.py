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
    pos = ""
    orth = ""
    gender = ""
    intro_text = "" 

    for child in entry:
        if child.tag == "gen":
            gender = child.text
        elif child.tag == "orth":
            orth = orth + f" | {child.text}"
        elif child.tag == "pos":
            pos = child.text
            intro_text = child.tail

    senses = parse_senses(entry, cur)
    
    cur.execute("""INSERT INTO entries
                (id, type, word, pos, orth, gen, intro)
                VALUES(?,?,?,?,?,?,?)""",
                (entry_id, entry_type, entry_word, pos, orth, gender, intro_text,)) 
                
    for key in senses:
        cur.execute("""INSERT INTO senses
                    (word_id, n, text)
                    VALUES(?,?,?)""",
                    (entry_id, key, senses.get(key),))

#THERE IS IMPORTANT INFORMATION BEFORE THE FIRST SENSE. UPDATE THIS TO EXTRACT THAT TOO.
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
            pos TEXT,
            orth TEXT,
            gen TEXT,
            intro TEXT)""")
cur.execute("""CREATE TABLE IF NOT EXISTS senses
            (word_id TEXT,
            n TEXT,
            text TEXT,
            FOREIGN KEY(word_id) REFERENCES entries(id))""")

tree = etree.parse("lat.ls.perseus-eng1.xml", parser)

for entry in tree.iter("entryFree"):
    store_entry_in_db(entry, cur)

con.commit()
