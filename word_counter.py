import string
try:
    with  open("sample.txt","r") as f:
        content=f.read()

except FileNotFoundError:
    print("File not found")
    exit()

content=content.lower()
content=content.translate(str.maketrans("","",string.punctuation))
words=content.split()
freq={}

for word in words:
    freq[word]=freq.get(word,0)+1

sorted_freq=sorted(freq.items(),key=lambda item:item[1],reverse=True)

top_five=sorted_freq[:5]

for word,count in top_five:
    print(f"{word}:{count}")