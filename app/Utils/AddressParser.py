import re

keywords_for_street_name = ('street name', 'street', 'marg', 'road', 'path', 'rasta', 'cross', 'ward', 'rd','main','stage','sadak','sector')
keywords_for_landmarks = ('behind', 'near', 'above', 'opp.', 'opp:', 'opposite', 'above', 'adj', 'adjacent','b/h','behind','below','beside','in front of','near','next to','nr','off', 'zone', 'phase','centre','hospital','school','college','quarter','opp','next','park','gate','garden','post','temple','mandir','hostel','jewellers')
keywords_apartments_name = ('apart', 'apart.','appt', 'apts', "arcade",	"bhavan",	"bhawan",	"bldg",	"building",	"cent",	"chamber",	"chember",	"complex",	"cpix",	"enclave",	"estate",	"height",	"house",	"housin",	"hsg",	"mall",	"niwas",	"palace",	"plaza",	"residenc",	"society",	"tower",
                            "trade",	"vihar",	"villa", "layout","colony","appartments", "slum", "chawl")
keywords_for_shop_house_no = ('shop n', 'shop number', 'gala n', 'store n', 'house n', 'home n', 'apartment', 'appt', 'flat', 'building n', 'room n', 'niwas', 'floor','door','no','houseno')
keywords_for_district_name = ('dist', 'district', 'jilha')
keywords_for_village_or_city = ('gaon', 'gav', 'village', 'pur', 'shahar', 'city', 'taluka', 'town', 'nagar', 'palle', 'palli','tehsil','bangalore')
keywords_for_special_characters = '[@-#%/\|]'  # special character set

dict_of_states = {
    "Andaman and Nicobar Islands": [
        'andaman', 'nikobar', 'andaman'
    ],
    "Andhra Pradesh": [
        'andhra', 'andra pradesh', 'andhrapradesh', 'andhra pradesh'
    ],
    "Arunachal Pradesh": [
        'arunachal', 'arunachal pradesh', 'arunachalpradesh'
    ],
    "Assam": [
        'assam', 'aasam', 'asaam', 'aasaam'
    ],
    "Bihar": [
        'bihar', 'bihaar'
    ],
    "Chandigarh": [
        'chandigarh', 'chandigad'
    ],
    "Chhattisgarh": [
        'chattisgarh', 'chattisgad', 'chhattisgarh', 'chhattisgad'
    ],
    "Dadra and Nagar Haveli": [
        'dadra', 'nagar haveli'
    ],
    "Daman and Diu": [
        'daman', 'diu'
    ],
    "Goa": [
        'goa'
    ],
    "Gujarat": [
        'gujrat', 'gujarat'
    ],
    "Haryana": [
        'haryana'
    ],
    "Himachal Pradesh": [
        'himachal', 'himachal pradesh', 'himachalpradesh'
    ],
    "Jammu and Kashmir": [
        'jammu', 'kashmir', 'jammu & kashmir'
    ],
    "Jharkhand": [
        'jharkhand'
    ],
    "karnataka": [
        'karnataka'
    ],
    "Kerala": [
        'kerla', 'kerala'
    ],
    "Lakshadweep": [
        'lakshadweep', 'lakshadveep', 'lakshadwip', 'lakshadvip'
    ],
    "Madhya Pradesh": [
        'madhya pradesh', 'madhyapradesh'
    ],
    "Maharashtra": [
        'maharashtra', 'maha rashtra'
    ],
    "Manipur": [
        'manipur'
    ],
    "Meghalaya": [
        'meghalay'
    ],
    "Mizoram": [
        'mizoram', 'mijhoram'
    ],
    "Nagaland": [
        'nagaland'
    ],
    "NCT of Delhi": [
        'delhi', 'nct of delhi','delli','dilli','dilli'
    ],
    "Odisha": [
        'odisa'
    ],
    "Puducherry": [
        'pondicherry', 'puducherry'
    ],
    "Punjab": [
        'punjab'
    ],
    "Rajasthan": [
        'rajasthan', 'rajastan'
    ],
    "Sikkim": [
        'sikkim'
    ],
    "Tamil Nadu": [
        'tamilnadu', 'tamil nadu'
    ],
    "Tripura": [
        'tripura'
    ],
    "Uttar Pradesh": [
        'uttarpradesh', 'uttar pradesh'
    ],
    "Uttarakhand": [
        'uttarakhand'
    ],
    "West Bengal": [
        'west bengal', 'bengal state'
    ],
}

def get_words_list(raw_text):
    words_list = list()
    for single_data in raw_text.split(sep=','):
        if (single_data != '') or (single_data != ' '):
            if single_data.strip() not in words_list:
                words_list.append(single_data.strip())
    return words_list

class KeywordsProvider:
    def __init__(self):
        self.keywords_for_street_name = keywords_for_street_name
        self.keywords_for_landmarks = keywords_for_landmarks
        self.keywords_for_shop_house_no = keywords_for_shop_house_no
        self.keywords_for_district_name = keywords_for_district_name
        self.keywords_for_village_or_city = keywords_for_village_or_city
        self.keywords_apartments_name = keywords_apartments_name
        self.dict_of_states = dict_of_states

def main(raw_address: str):
    try:
        keywords = KeywordsProvider()
        ParsedAddress = {}
        states_found, districts_found, village_or_citys_found, street_names_found, landmarks_found, building_names_found, shop_house_nos_found, unassigned_found, words_found = set(), set(), set(), set(), set(), set(), set(), set(), set()

        #   raw_address: str = raw_address.strip()
        ParsedAddress['raw_address'] = [raw_address]

        words_in_address = get_words_list(raw_address)
        # ParsedAddress['words_in_address'] = words_in_address

        Country: str = "India"
        ParsedAddress['Country'] = [Country]

        pin_codes_found = ', '.join(set(re.findall("\d{6,}", raw_address)))
        ParsedAddress['pin_codes_found'] = [pin_codes_found]

        for key in keywords.dict_of_states.keys():
            for keyword in dict_of_states[key]:
                for word in words_in_address:
                    if word.find(keyword) != -1:
                        states_found.add(key)
                        words_found.add(key)

        states_found = ', '.join(states_found)
        ParsedAddress['states_found'] = [states_found]

        # parse other details
        for word in words_in_address:
            for district in keywords.keywords_for_district_name:
                if district in word:
                    districts_found.add(word)
                    words_found.add(word)
                    # if word.capitalize() in words_in_address:
                    #   words_in_address.remove(word)

            for village_or_city in keywords.keywords_for_village_or_city:
                if village_or_city in word.split():
                    village_or_citys_found.add(word)
                    words_found.add(word)
                    # if word.capitalize() in words_in_address:
                    #   words_in_address.remove(word)

            for street_name in keywords.keywords_for_street_name:
                if street_name in word.split():
                    street_names_found.add(word)
                    words_found.add(word)
                    # if word.capitalize() in words_in_address:
                    #   words_in_address.remove(word)

            for landmark in keywords.keywords_for_landmarks:
                if landmark in word.split():
                    landmarks_found.add(word)
                    words_found.add(word)
                    # if word.capitalize() in words_in_address:
                    #   words_in_address.remove(word)

            for building_name in keywords.keywords_apartments_name:
                if building_name in word.split():
                    building_names_found.add(word)
                    words_found.add(word)
                    # if word.capitalize() in words_in_address:
                    #   words_in_address.remove(word)

            for shop_house_no in keywords.keywords_for_shop_house_no:
                if shop_house_no in word.split():
                    shop_house_nos_found.add(word)
                    words_found.add(word)
                if word.isdigit() == True and len(word) < 6:
                    shop_house_nos_found.add(word)
                    words_found.add(word)

                    # if word.capitalize() in words_in_address:
                    #   words_in_address.remove(word)

            if (bool(re.search('^[a-zA-Z0-9 ]*$', word)) == False):
                shop_house_nos_found.add(word)
                words_found.add(word)
                # if word.capitalize() in words_in_address:
                #   words_in_address.remove(word)

        UnassignedWords = list(set(words_in_address).difference(set(words_found)))

        ParsedAddress['districts_found'] = list(districts_found)
        ParsedAddress['village_or_citys_found'] = list(village_or_citys_found)
        ParsedAddress['street_names_found'] = list(street_names_found)
        ParsedAddress['landmarks_found'] = list(landmarks_found)
        ParsedAddress['building_names_found'] = list(building_names_found)
        ParsedAddress['shop_house_nos_found'] = list(shop_house_nos_found)
        ParsedAddress['UnassignedWords'] = UnassignedWords
        ParsedAddress['states_found'] = list([states_found])

        return ParsedAddress
    except:
        return raw_address



