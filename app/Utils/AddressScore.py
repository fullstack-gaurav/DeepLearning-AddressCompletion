class TreeNode:
    def __init__(self, name, value):
        self.name = name
        self.value = value
        self.children = []

import pickle
import numpy as np
import os.path as osp
from pathlib import Path
from strsimpy.normalized_levenshtein import NormalizedLevenshtein
normalized_levenshtein = NormalizedLevenshtein()

dir = osp.join(Path(__file__).parent.absolute(), 'resource/').replace("/Utils","")
with open(dir+'InVocab_TreeStructure_V2.pkl', 'rb') as file:
    InVocab_TreeStructure = pickle.load(file)


def find_state(state):
    for state_node in InVocab_TreeStructure.children:
      if state_node.name == state:
        return 'Matched'

def find_pin(state, pin):
    city = str(int(int(pin) % 100))

    for state_node in InVocab_TreeStructure.children:
      if state_node.name == state:
        for city_node in state_node.children:
          if city_node.name == city:
            for pin_node in city_node.children:
              if pin_node.name == pin:
                return 'Matched'

def find_locality(state, pin):
    city = str(int(int(pin) % 100))

    for state_node in InVocab_TreeStructure.children:
      if state_node.name == state:
        for city_node in state_node.children:
          if city_node.name == city:
            for pin_node in city_node.children:
              if pin_node.name == pin:
                locality = [i[0] for i in pin_node.value]
                return locality


def main(ParsedAddress: dict):
  locality = find_locality(ParsedAddress['states_found'][0], ParsedAddress['pin_codes_found'][0])


  building_names_match=[]
  if len(ParsedAddress['building_names_found'])>0:
    for i in ParsedAddress['building_names_found']:
      if i in locality:
        building_names_match.append(1)
      else:
        building_names_match.append(0)

  street_names_match=[]
  if len(ParsedAddress['street_names_found'])>0:
    for i in ParsedAddress['street_names_found']:
      if i in locality:
        street_names_match.append(1)
      else:
        street_names_match.append(0)


  landmarks_match=[]
  if len(ParsedAddress['landmarks_found'])>0:
    for i in ParsedAddress['landmarks_found']:
      if i in locality:
        landmarks_match.append(1)
      else:
        landmarks_match.append(0)

  pin_match = find_pin(ParsedAddress['states_found'][0], ParsedAddress['pin_codes_found'][0])
  state_match = find_state(ParsedAddress['states_found'][0])

  AddressMatch = {'building_names' : building_names_match,
                  'street_names' : street_names_match,
                  'landmarks' : landmarks_match,
                  'pin' : pin_match,
                  'state' : state_match
                  }

  if len(building_names_match) > 0: Score_Building = np.sum(building_names_match) / len(building_names_match)
  else: Score_Building = 0

  if len(street_names_match) > 0: Score_Street = np.sum(street_names_match) / len(street_names_match)
  else: Score_Street = 0

  if len(landmarks_match) > 0: Score_Landmarks = np.sum(landmarks_match) / len(landmarks_match)
  else: Score_Landmarks = 0

  if pin_match == 'Matched': Score_Pin = 1
  else: Score_Pin = 0

  if state_match == 'Matched': Score_State = 1
  else: Score_State = 0

  Score  = np.average([Score_Building, Score_Street, Score_Landmarks, Score_Pin, Score_State])

  Output = {'AddressMatch': AddressMatch,
            'AddressScore': Score,
            'Entity_AddressScore': {'Score_Building': Score_Building,
                            'Score_Street': Score_Street,
                            'Score_Landmarks': Score_Landmarks,
                            'Score_Pin': Score_Pin,
                            'Score_State': Score_State}
            }

  return Output









