import re
import sys

def read_file(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        return file.read()
def search_file(pattern,file_name):
    return re.findall(pattern, read_file(file_name))
def main():
    try:
        pattern = sys.argv[1]
        file = sys.argv[2]
    except Exception as e:
        pattern = r'a[a-z]+er'
        file = "word_list.txt"
        
    for i in search_file(pattern,file):
        print(i)
    
if __name__ == '__main__':
    main()

    