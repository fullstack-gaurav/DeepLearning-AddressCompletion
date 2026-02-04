import pickle
from keras.models import load_model
import numpy as np
import re
import os.path as osp
from pathlib import Path
from strsimpy.normalized_levenshtein import NormalizedLevenshtein
normalized_levenshtein = NormalizedLevenshtein()

dir = osp.join(Path(__file__).parent.absolute(), 'resource/').replace("/Utils","")

# Loading the model and files
Word_LabelEncoder = pickle.load(open(dir + 'Word_LabelEncoder_V2.pkl', 'rb'))
LSTM_model = load_model(dir + 'LSTM_ManytoOne.h5')


class TreeNode:
    def __init__(self, name, value):
        self.name = name
        self.value = value
        self.children = []
with open(dir + 'InVocab_TreeStructure_V2.pkl', 'rb') as file:
    InVocab_TreeStructure = pickle.load(file)


def Similar_Invocab_word(OOV_word, word_vocab):
  Similarity_score = []
  for i in word_vocab:
    Similarity_score.append(normalized_levenshtein.distance(OOV_word, i))
  return word_vocab[Similarity_score.index(np.min(Similarity_score))]

def find_Word_Token(state, city, pin):
    for state_node in InVocab_TreeStructure.children:
      if state_node.name == state:
        for city_node in state_node.children:
          if city_node.name == city:
            for pin_node in city_node.children:
              if pin_node.name == pin:
                return pin_node.value

def OOV_to_Invocab_replacement(word_token: list, state: str, pin: str):
    try:
        city = str(int(int(pin) % 100))

        if state == None: state = 'karnataka'
        if city == None: state = '1'
        if pin == None: pin = '571101'

        state = re.sub('[^a-zA-Z0-9]', '_', state)
        state = state.replace(" ", "_")

        Invocab_word_List = find_Word_Token(state, city, pin)
        if Invocab_word_List == None: Invocab_word_List = find_Word_Token('karnataka', '1', "571101")

        Invocab_word_List = [i[0] for i in Invocab_word_List]

        x1 = [i[0] if i[0].lower() in Invocab_word_List else Similar_Invocab_word(i[0].lower(), Invocab_word_List) for i in word_token]
        x2 = [i[1] if i[1].lower() in Invocab_word_List else Similar_Invocab_word(i[1].lower(), Invocab_word_List) for i in word_token]

        Invocab_word_token = [[x1[i], x2[i]] for i in range(len(x1))]
        return Invocab_word_token

    except:
        return None

def InVocab_Token_Encoding(word_token):
  try:
    return [[Word_LabelEncoder[i[0].lower()],Word_LabelEncoder[i[1].lower()]] for i in word_token]
  except:
    return [[1,1]]

def LSTM_Model_Prediction(add_token_encoded):
    # if len(add_token_encoded[0])>0:
      model_Prediction = LSTM_model.predict(add_token_encoded)
      model_Score = [float(i[0][0]) for i in model_Prediction]
      model_Output = ["comma" if i >= 0.4 else "space" for i in model_Score]
      return [model_Output, model_Score]

def LSTM_Model_Prediction_Address(input_add_token, LSTM_model_Output):
  try:
    input_add = input_add_token
    predicted_spearator = LSTM_model_Output
    index=0
    result=[]
    for i in input_add:
      x = i
      x.extend([predicted_spearator[index]])
      result.append(x)
      index=index+1

    Predicted_address = [" ".join([i[0],i[2]]) for i in result]
    Predicted_address = (" ".join(Predicted_address).replace(" ","").replace("comma",", ").replace("space"," ")
                         + input_add[len(input_add)-1][1].strip())

    Predicted_address = re.sub(' +', ' ', Predicted_address).strip()
    Predicted_address = re.sub(re.compile(r'(,\s){2,}'), ', ', Predicted_address)
    return Predicted_address.strip()
  except: return None

def main(Input_bigram: list, state: str, pin:str):
    InVocab_Token = OOV_to_Invocab_replacement(Input_bigram, state, pin)
    Token_Encoding = InVocab_Token_Encoding(InVocab_Token)
    LSTM_Model_Output = LSTM_Model_Prediction(Token_Encoding)
    LSTM_Predicted_Address = LSTM_Model_Prediction_Address(Input_bigram, LSTM_Model_Output[0])
    return [LSTM_Predicted_Address, LSTM_Model_Output[1]]

