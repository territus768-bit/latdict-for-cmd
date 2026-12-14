from lxml import etree
import requests

parser = etree.XMLParser(
    load_dtd=True,
    resolve_entities=True,
    no_network=False
)

tree = etree.parse("lat.ls.perseus-eng1.xml", parser)

for entry in tree.iter("entryFree"):
    print(entry.get("key"))


#root = tree.getroot()
#print(root.tag)

