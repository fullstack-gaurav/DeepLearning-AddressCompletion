import json
import re
import pandas as pd
import os.path as osp
from pathlib import Path


dir = osp.join(Path(__file__).parent.absolute(), 'resource/').replace("/Utils","")
LastName = pd.read_csv(dir + "LastName.csv")['SurName'].tolist()


class AddressPreprocessing:
    # def __init__(self, add_input: str):
    #     self.address, self.primarySource, self.pincode, self.city, self.state = self.EntityExtraction(add_input)
    #     self.cleanedaddress = self.addressCleaning(self.address, self.pincode, self.city, self.state)
    #     self.standardaddress = self.addressStandardization(self.cleanedaddress)

    def EntityExtraction(self, add_input: str):
        add_input = add_input.replace("\n", ", ")
        add_input = json.loads(add_input)

        address = add_input['addressText'].strip()
        # primarySource = add_input['primarySource'].strip()
        pincode = add_input['pincode'].strip()
        city = add_input['city'].strip()
        state = add_input['state'].strip()
        return address, pincode, city, state

    def addressCleaning(self, address:str, pincode:str, city:str, state:str):
        address = address.lower().strip()
        address = address.replace(pincode,"").replace(city.lower(),"").replace(state.lower(),"")
        address = address + ", " + city + ", " + state + ", " + pincode
        address = str(address)
        address = re.sub(' +', ' ', address).strip()
        address = re.sub(re.compile(r'(,\s){2,}'), ', ', address)
        if address[0] == ",": address = address[1:]
        if address[-1] == ",": address = address[:-1]
        return address

    def addressStandardization(self, address: str):
        if address.count("-") >= 3: address = address.replace("-", " ")

        address = address.replace("\n", ",").replace(".", " ").replace("null", "")

        # Standardizing Name Initials
        address = re.sub(r"\bs/o\b", "ZZZ ", address)
        address = re.sub(r"\bs/o-", "ZZZ ", address)
        address = re.sub(r"\bs o \b", "ZZZ ", address)
        address = re.sub(r"\bs/o:\b", "ZZZ ", address)
        address = re.sub(r"\bc o \b", "ZZZ ", address)
        address = re.sub(r"\bco \b", "ZZZ ", address)
        address = re.sub(r"\bc/o\b", "ZZZ ", address)
        address = re.sub(r"\bd o\b", "ZZZ ", address)
        address = re.sub(r"\bd/o\b", "ZZZ", address)
        address = re.sub(r"\bw/o\b", "ZZZ", address)
        address = re.sub(r"\bmr\b", "ZZZ", address)
        address = re.sub(r"\bMrs\b", "ZZZ", address)

        # Standarizing Special characters
        address = re.sub('[^,a-zA-Z0-9 \n\s]', '', address)


        # Standardizing Person's name
        try:
            Surname_index = [i for i in range(len(address.replace(",", " ").split(" "))) if
                             address.replace(",", " ").split(" ")[i].lower() in LastName][0]
            if Surname_index >= 1: address = address.replace(address.replace(",", " ").split(" ")[Surname_index], "AAA").replace(address.replace(",", " ").split(" ")[Surname_index - 1], "")
        except:
            pass

        # Standardizing alpha-numeric and numerical values
        dic_alphanum = {}
        dic_digit = {}

        for i in address.replace(",", " ").split(" "):
            if i.isdigit() == True and len(i) >= 1: dic_digit[i] = len(i) * 'X'
            if i.isalpha() == False and len(i) >= 1: dic_alphanum[i] = len(i) * 'Y'

        for i in dic_digit.keys():
            address = re.sub(r"\b{}\b".format(i), dic_digit[i], address)
        for i in dic_alphanum.keys():
            address = re.sub(r"\b{}\b".format(i), dic_alphanum[i], address)

        for i in address.replace(",", " ").split(" "):
            if i.isalpha() == False and len(i) >= 1: dic_alphanum[i] = len(i) * 'Y'
        for i in dic_alphanum.keys():
            address = re.sub(r"\b{}\b".format(i), dic_alphanum[i], address)

        address = re.sub(' +', ' ', address).strip()
        address = re.sub(re.compile(r'(,\s){2,}'), ', ', address)

        # Removing starting and ending commas
        if address[0] == ",": address = address[1:]
        if address[-1] == ",": address = address[:-1]

        return address

    def Tokennization(self, address: str):
        try:
            address = address.split(" ")
            Input_bigram = [[address[i], address[i + 1]] for i in range(len(address) - 1)]
            return Input_bigram
        except:
            return None

def main(add_input: str):
    add_object = AddressPreprocessing()
    address, pincode, city, state = add_object.EntityExtraction(add_input)
    cleaned_address = add_object.addressCleaning(address, pincode, city, state)
    standard_address = add_object.addressStandardization(cleaned_address)
    Input_bigram = add_object.Tokennization(standard_address)
    return [Input_bigram, state, pincode]