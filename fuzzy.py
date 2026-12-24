from rapidfuzz import process, fuzz, utils
from rapidfuzz import distance
import sqlite3

def fuzzy_matches(key: str, cur: Cursor) -> list:
    res = cur.execute("""SELECT word FROM entries""")
    choices = [word[0] for word in res.fetchall()]
    query = [key]

    matcher = process.Matcher(choices, distance.DamerauLevenshtein.distance, processor=utils.default_process)
    matches = matcher.topk(query, 50).indices[0]
    result = []
    for index in matches:
        if choices[index] not in result:
            result.append(choices[index])
        if len(result) >= 10:
            break

    return result
