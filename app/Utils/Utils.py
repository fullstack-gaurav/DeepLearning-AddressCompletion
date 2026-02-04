import json
import re
from collections import Counter
import pandas as pd
import os.path as osp
from pathlib import Path


dir = osp.join(Path(__file__).parent.absolute(), 'resource/').replace("/Utils","")
LastName = pd.read_csv(dir + "/LastName.csv")['SurName'].tolist()

def AddressDecoder(add_input: str, add_1: str, pincode: str):
    add_input = add_input.replace("\n", ", ")
    add_input = json.loads(add_input)
    add_raw = add_input['addressText'].strip().lower()
    add_raw = add_raw.replace("\n" ," ")
    add_1 = add_1.lower()

    # Pre-processing on add raw
    if add_raw.count("-") >= 3: add_raw = add_raw.replace("-"," ")

    # Standarizing Special characters
    add_raw = re.sub('[^,a-zA-Z0-9 \n\s]', '', add_raw)
    add_raw = re.sub(' +', ' ', add_raw)

    # Replacing consecutive commas and new line
    add_raw = add_raw.replace("\n" ,",").replace("." ," ").replace("  " ," ").replace(",,,",",").replace(",,",",").replace(", ," ,",")
    add_raw = add_raw.replace("null" ,"")



    list_digit = []
    list_alphanum = []
    dic_surname ={}
    Name_Initials = ['s/o', 'd/o', 'w/o', 'Mr.', 'Mr', 'Mrs.', 'Mrs', 's o ', 'c o ', 'co ', 's/o:', 'd o']

    add_1 = add_1.replace('xxxxxx', pincode)

    # Cleaning keywords
    add_1 = add_1.replace("\n", ",").replace(".", " ").replace("  ", " ").replace(",,,", ",").replace(",,",
                                                                                                      ",").replace(
        ", ,", ",")
    add_1 = add_1.replace("null", "")
    add_1 = add_1.replace(":", "").replace('pin_', "")
    add_1 = re.sub(r'\b rd \b', "rd ", add_1)
    add_1 = re.sub(r'\b th \b', "th ", add_1)
    add_1 = add_1.replace("h.no.", "HouseNo ").replace("h.no", "HouseNo ").replace("hno:", "HouseNo ").replace(
        "h no-", "HouseNo ").replace("h no", "HouseNo ")
    add_1 = add_1.replace("cross", " cross ").replace("main", " main ").replace("plot", " plot ").replace("ward",
                                                                                                          " ward ").replace(
        "block", " block ").replace("layout", " layout ")

    # Surname replacement
    if len(re.findall(r'\bso\b', add_raw)) >= 1: add_1 = re.sub(r"\bzzz\b", 's/o', add_1)
    if len(re.findall(r'\bs o\b', add_raw)) >= 1: add_1 = re.sub(r"\bzzz\b", 's/o ', add_1)
    if len(re.findall(r'\bdo\b', add_raw)) >= 1: add_1 = re.sub(r"\bzzz\b", 'd/o', add_1)
    if len(re.findall(r'\bwo\b', add_raw)) >= 1: add_1 = re.sub(r"\bzzz\b", 'w/o', add_1)
    if len(re.findall(r'\bmr\b', add_raw)) >= 1: add_1 = re.sub(r"\bzzz\b", 'Mr.', add_1)
    if len(re.findall(r'\bmrs\b', add_raw)) >= 1: add_1 = re.sub(r"\bzzz\b", 'Mrs.', add_1)
    if len(re.findall(r'\bc o\b', add_raw)) >= 1: add_1 = re.sub(r"\bzzz\b", 'c/o ', add_1)
    if len(re.findall(r'\bco\b', add_raw)) >= 1: add_1 = re.sub(r"\bzzz\b", 'c/o ', add_1)
    if len(re.findall(r'\bd o\b', add_raw)) >= 1: add_1 = re.sub(r"\bzzz\b", 'd/o', add_1)

    # Number replacement
    for i in add_raw.replace(".", " ").replace(",", " ").split(" "):
        if i not in Name_Initials and i.isdigit() == True and len(i) >= 1:
            list_digit.append([len(i) * 'x', i])

        if i not in Name_Initials and i.isdigit() == False and i.isalpha() == False and len(i) >= 1:
            list_alphanum.append([len(i) * 'y', i])

    for i in list_digit: add_1 = re.sub(r'\b{}\b'.format(i[0]), i[1], add_1, 1)
    for i in list_alphanum: add_1 = re.sub(r'\b{}\b'.format(i[0]), i[1], add_1, 1)

    # Name replacement
    try:
        Surname_index = [i for i in range(len(add_raw.replace(",", " ").split(" "))) if
                         add_raw.replace(",", " ").split(" ")[i].lower() in LastName][0]
        if Surname_index >= 1: add_1 = add_1.replace("aaa",add_raw.replace(",", " ").split(" ")[Surname_index - 1] + " " +add_raw.replace(",", " ").split(" ")[Surname_index])
    except: pass

    # Removing duplicate tokens (comma delimiter) and words
    input = add_1
    input = ",".join([i.strip() for i in input.split(",")])
    input = input.split(",")
    UniqW = Counter(input)

    for i in UniqW.items():
        add_1 = add_1.replace(i[0], "", i[1] - 1)

    add_1 = add_1.strip().replace(", ,", ",").replace(", ,", ",").replace(",,", ",").replace(",,", ",").strip()
    if add_1[0] == ",": add_1 = add_1[1:]
    if add_1[-1] == ",": add_1 = add_1[:-1]

    add_1 = re.sub(' +', ' ', add_1)
    add_1 = add_1.replace(", ,", ",")
    add_1 = re.sub(re.compile(r'(,\s){2,}'), ', ', add_1)

    return add_1

