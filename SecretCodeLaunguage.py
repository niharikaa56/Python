import random
import string
choice=input("You want to Code or Decode").lower()
if choice=='code':
    text=input("enter the word")
    print(len(text))
    if(len(text)>=3):
        new_text=(text[1:])
        # print(new_text)
        start_random = ''.join(random.choices(string.ascii_letters, k=3))
        end_random = ''.join(random.choices(string.ascii_letters, k=3))
        result=start_random+new_text+end_random
        print(result)
    else:
        rev_text=text[::-1]
        print(rev_text)
elif choice=='decode':
    text=input("enter the word")
    print(len(text))
    if(len(text)<3):
        rev_text=text[::-1]
        print(rev_text)
    else:
        new_text=(text[3:-3])
        print(new_text)