from lxml import etree
import sqlite3

tree = etree.parse("test_xml.xml")

for child in tree.getroot():
    if child.tag == "sense":
        print("".join(child.itertext()))


