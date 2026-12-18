from lxml import etree
import requests
import sqlite3

def store_entry_in_db(entry, cur):
    #These are the data fields for the entries table
    entry_id = entry.get("id")
    entry_type = entry.get("type")
    entry_key = entry.get("key")
    orth_text = ""
    gender = ""

    #these are the data fields for the senses table
    sense_id = ""
    n = ""
    level = 0
    sense_text = ""

    for child in entry:
        if child.tag == "gen":
            gender = child.text
        elif child.tag == "orth":
            orth_text = child.text
#        elif child.tag == "sense":
#            sense_text = get_sense_text(child, "")
#            print(sense_text)

    cur.execute("""INSERT INTO entries (id, type, key, orth, gen)
                VALUES(?,?,?,?,?)""", (entry_id, entry_type, entry_key, orth_text, gender,)) 
                
    print(entry_id)
    print(entry_type)
    print(entry_key)
    print(orth_text)
    print(gender)
    print("SENSES:")
    parse_senses(entry, cur)
#    print(sense_id)
    #print(sense_text)
    print("------------------------")

def parse_senses(entry, cur):
    senses = {}
    for child in entry:
        if child.tag == "sense":
            N = child.get("n")
            if N in senses:
                senses[N] = senses[N] + " " + get_sense_text(child, "")
            else:
                senses[N] = get_sense_text(child, "")
    print(senses)

def get_sense_text(node, text):
    #if node.tag == "sense" or node.tag == "hi":
    text += node.text or ""
    for child in node:
        text = get_sense_text(child, text) 
        text += child.tail or ""
    return text
    
#root = tree.getroot()
#print(root.tag)
#make sure to study how to write this for yourself
parser = etree.XMLParser(
    load_dtd=True,
    resolve_entities=True,
    no_network=False
)

con = sqlite3.connect("perseus-latin.db")
cur = con.cursor()

cur.execute("""CREATE TABLE IF NOT EXISTS entries 
            (id TEXT,
            type TEXT,
            key TEXT,
            orth TEXT,
            gen TEXT)""")

cur.execute("""CREATE TABLE IF NOT EXISTS senses
            (id TEXT,
            word TEXT,
            n TEXT,
            level INTEGER,
            text TEXT)""")

tree = etree.parse("lat.ls.perseus-eng1.xml", parser)

for entry in tree.iter("entryFree"):
    store_entry_in_db(entry, cur)

    #entry_data = (entry_id, entry_type, entry_key, orth_text, gender,)
    #sense_data = (sense_id, word, level, n, text,)
    #con.execute("""INSERT INTO entries (id, type, key, orth, gen)
                #VALUES (?,?,?,?,?)""", entry_data)
    #con.execute("""INSERT INTO senses (id, word, level, n, text)
                #VALUES (?,?,?,?,?)""", sense_data)
res = cur.execute("SELECT count(*) FROM entries")
print(res.fetchall())
con.commit()
