# AddressParser with an address score


class TreeNode:
    def __init__(self, name, value):
        self.name = name
        self.value = value
        self.children = []

import Utils.Utils as Utils
import Utils.PreProcessing as PreProcessing
import Utils.LSTMscoring as LSTMscoring
import Utils.Word2vec as Word2vec
import Utils.AddressParser as AddressParser
import Utils.AddressScore as AddressScore
import json


def main(add_input: str):
    Input_bigram = PreProcessing.main(add_input)
    Predicted_Address_1 = LSTMscoring.main(Input_bigram[0], Input_bigram[1], Input_bigram[2])
    Predicted_Address_2 = Word2vec.main(Predicted_Address_1[0], Predicted_Address_1[1])
    AddressDecoded = Utils.AddressDecoder(add_input, Predicted_Address_2,  Input_bigram[2])
    ParsedAddress = AddressParser.main(AddressDecoded)
    Score = AddressScore.main(ParsedAddress)

    Output = {'ParsedAddress': ParsedAddress,
              'AddressScore': Score}

    return Output

# add_input = '{"addressText":"house no 8990, so Santoshi kumar, Balaji layout 2nd main 7th cross , kogilu agrahara main road kogilu cross , Bangalore,  Karnataka  ","pincode":"560064","city":"Bangalore","state":"Karnataka"}'
#
# Output = main(add_input)
# print(json.dumps(Output, indent = 2))




