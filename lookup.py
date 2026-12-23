import sqlite3
from pprint import pp
from fuzzy import (cost, D)
from rfuzzy import fuzzy_matches

def lookup (key: str) -> None:
    """Takes a word as input, then either prints the entries corresponding to the word, or prints approximate matches if the word is not in the dictionary"""
    con = sqlite3.connect("perseus-latin.db")
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    res = cur.execute("""SELECT * FROM entries
                        WHERE word == ?""", (key,))
    entries = res.fetchall()

    #check if any matches were found    
    if entries == []:
        #get all words in the dictionary
        res = cur.execute("""SELECT word FROM entries""")
        words = [word[0] for word in res.fetchall()]
        
        #This will store a list of words corresponding to levenshtein distances
        distances = {}

        for word in words:
            #find the levenshtein distance of each word from the input
            levenshtein = cost(key, word)
            if levenshtein in distances:
                distances[levenshtein].append(word)
            else:
                distances[levenshtein] = [word]

        i = 1
        suggestions = []
        while(len(suggestions) <= 10):
            #turn into a set to remove duplicates
            #Why not keep it as a set?
#            suggestions += list(set(distances.get(i, []))) 
            suggestions += distances.get(i, [])
            i += 1
        print(f"My stuff: {suggestions[:10]}")
        print(f"rapid: {fuzzy_matches(key, cur)}")
    
    else:
        for entry in entries:
            for key in entry.keys():
                print(f"{key}: {entry[key]}")
            senses = find_senses(entry["id"], cur)
            for sense in senses.items():
                print(f"{sense[0]}: {sense[1]}\n")
            print("-----------------------------------")

def find_senses(ID: str, cur: Cursor) -> dict:
    """Retrieve the senses corresponding to a given entry, using the entry's ID"""
    res = cur.execute("""SELECT n, text FROM senses
                      WHERE word_id == ?""", (ID,))
    senses = res.fetchall()
    
    result = {}
    for sense in senses:
        result[sense["n"]] = sense["text"]

    return result

lookup("iuvo")
