import re 


with open("the-verdict.txt","r",encoding="utf-8") as f:
    raw_text= f.read()
#counting chars in text
print("total nu mber of chars",len(raw_text))
print(raw_text[:99])

# remove white spaces and puntuation
preprocess=re.split(r'([,.:;?_!"\']|--|\s)',raw_text)
preprocess=[item.strip() for item in preprocess if item.strip()]
print(preprocess[:30])
print(len(preprocess))

#remove duplucates
all_words = sorted(set(preprocess))
print(len(all_words))
print(all_words[:30])