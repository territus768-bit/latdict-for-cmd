from lxml import etree
import requests
import sqlite3

#make sure to study how to write this for yourself
parser = etree.XMLParser(
    load_dtd=True,
    resolve_entities=True,
    no_network=False
)

con = sqlite3.connect("perseus-latin.db")
cur = con.cursor()

con.execute("""CREATE TABLE IF NOT EXISTS entries 
            (id TEXT NOT NULL,
            type TEXT NOT NULL,
            key TEXT NOT NULL,
            orth TEXT NOT NULL,
            gen TEXT NOT NULL,
            senses TEXT NOT NULL)""")

#con.execute("""CREATE TABLE IF NOT EXISTS senses
 #           (id TEXT NOT NULL,
  #          number TEXT NOT NULL,
  #          level INTEGER NOT NULL,
   #         text_plain TEXT NOT NULL,
    #        text_formatted TEXT NOT NULL)""")
tree = etree.parse("lat.ls.perseus-eng1.xml", parser)

for entry in tree.iter("entryFree"):
    entry_id = entry.get("id")
    entry_type = entry.get("type")
    entry_key = entry.get("key")
    orth_text = "" #is there another way to initialize elements?
    for child in entry: #Since lxml stores sub-elements as a list in the element, I iterate through it since I can access it like a dictionary.
        if child.tag == "orth":
            orth_text = child.text 
    gender = ""
    for child in entry:
        if child.tag == "gen":
            gender = child.text
    print(entry_id)
    print(entry_type)
    print(entry_key)
    print(orth_text)
    print(gender)
    print("------------------------")

#root = tree.getroot()
#print(root.tag)

