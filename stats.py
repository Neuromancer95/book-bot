# counts total words in the text
def get_num_count(text):
    words = text.split()
    count = len(words)
    return count

def char_count(text):
    dic = {}
    for i in text:
        char = i.lower()
        if char in dic:
            dic[char] += 1
        else:
            dic[char] = 1
    return dic

def sort_on(item):
    return item["num"]
def chars_dict_to_sorted_list(i):
    sorted_list = []
    for num_chars_dict in i:
        dic = {"char": num_chars_dict, "num": i[num_chars_dict]}
        sorted_list.append(dic)
    sorted_list.sort(reverse=True, key=sort_on)
    return sorted_list


