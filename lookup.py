import sqlite3
from rapidfuzz import process, fuzz, utils
from rapidfuzz import distance
import sys
import os

def lookup (key: str) -> None:
    """Takes a word as input, then either prints the entries corresponding to the word, or prints approximate matches if the word is not in the dictionary"""
    #This is to check whether we are running from source or if we are running from PyInstaller so we can access the db.
    if getattr(sys, "frozen", False):
        base_path = sys._MEIPASS
    else:
        base_path = os.path.dirname(os.path.abspath(__file__))

    db_path = os.path.join(base_path, "perseus-latin.db")
    
    con = sqlite3.connect(db_path)
    con.row_factory = sqlite3.Row
    cur = con.cursor()
    res = cur.execute("""SELECT * FROM entries
                        WHERE word == ?""", (key,))
    entries = res.fetchall()

    #check if any matches were found    
    if entries == []:
        suggestions = fuzzy_matches(key, cur)
        print("Word not found. Did you meant one of the following? Enter the corresponding number to search for that word.\nEnter a forward slash \"/\" to exit.")
        for i in range(len(suggestions)):
            print(f"{i + 1}: {suggestions[i]}")
        while True:
            option = input()
            if option == "/":
                print("Exiting.")
                return
            try: 
                num = int(option)
            except ValueError:
                print("Invalid input; please try again.")
            else:
                try:     
                    lookup(suggestions[num - 1])
                    break
                except IndexError:
                    print("The integer you intered is out of range, please try again and enter an integer that you see on the screen.")
 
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

def fuzzy_matches(key: str, cur: Cursor) -> list:
    """Takes string as input, then finds the ten highest ranked words in the dictionary according to Damerau-Levnshtein distance"""
    res = cur.execute("""SELECT word FROM entries""")
    choices = [word[0] for word in res.fetchall()]
    query = [key]
 
    matcher = process.Matcher(choices, distance.DamerauLevenshtein.distance, processor    =utils.default_process)
    matches = matcher.topk(query, 50).indices[0]
    result = []
    for index in matches:
        if choices[index] not in result:
           result.append(choices[index])
        if len(result) >= 10:
            break
    #consider using filter() instead of a list comprehension
    #result = [choices[index] for index in matches if choices[index] not in result]
 
    return result

if __name__ == "__main__":
    print(sys.argv[1])
    lookup(sys.argv[1])
