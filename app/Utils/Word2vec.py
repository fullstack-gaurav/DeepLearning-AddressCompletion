import pickle
import json
import os.path as osp
from pathlib import Path


dir = osp.join(Path(__file__).parent.absolute(), 'resource/').replace("/Utils","")
Word2vec_TopWords_Separator = pickle.load(open(dir + 'TopWords_Separator.pkl', 'rb'))

def main(add: str, model_Score: list):
    try:
        add_token = add.split(" ")
        new_token_dic = {}
        index = 0

        for i in add_token:
            if model_Score[index] >= 0.3 and model_Score[index] <= 0.6:
                if i.replace(",", "") in Word2vec_TopWords_Separator.keys():
                    new_token_dic[i] = (
                                Word2vec_TopWords_Separator[i.replace(",", "")]['Before_separator'] + i.replace(",",
                                                                                                                "") +
                                Word2vec_TopWords_Separator[i.replace(",", "")]['After_separator']).replace("comma",
                                                                                                            ", ").replace(
                        "space", " ")
            index += 1
            index = np.min([index, len(model_Score) - 1])

        for i in new_token_dic.keys():
            add = re.sub(r'\b{}\b'.format(i), new_token_dic[i], add)
            add = add.replace(" ,", ", ")

            add = add.replace("  ", " ").replace(",,", ",")
            add = add.strip()
            if add[0] == ',': add = add[1:]
            if add[-1] == ',': add = add[:-1]

        add = re.sub(' +', ' ', add).strip()
        add = re.sub(re.compile(r'(,\s){2,}'), ', ', add)

        return add

    except:
        return add


