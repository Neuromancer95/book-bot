#imports from stats and sys
from stats import get_num_count
from stats import char_count
from stats import chars_dict_to_sorted_list
import sys
if len(sys.argv) != 2:
    print("Usage: python3 main.py <path_to_book>")
    sys.exit(1)
path = sys.argv[1]

def get_book_text(path): 
    with open(path) as f:
        book_text = f.read()
    return book_text
#report fuction
def print_report(path, num_words, report):
    print("============ BOOKBOT ============")
    print(f"Analyzing book found at {path}...")
    print("----------- Word Count ----------")
    print(f"Found {num_words} total words")
    print("--------- Character Count -------")
    for i in report:
        if not i["char"].isalpha():
            continue
        print(f"{i['char']}: {i['num']}")
    print("============= END ===============")

#outputs total word count to terminal
def main():
   text = get_book_text(path)
   num_words = get_num_count(text)
   stat_count = char_count(text)
   report = chars_dict_to_sorted_list(stat_count)
   print_report(path, num_words, report)
main()

    


    

