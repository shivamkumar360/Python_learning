import string

def freq_anal(sentence):
    sentence=sentence.lower()
    sentence=sentence.translate(str.maketrans("","",string.punctuation))
    counter={}
    words=sentence.split()
    for word in words:
        counter[word]=counter.get(word,0)+1
    sorted_counter=sorted(counter.items(),key=lambda item:(-item[1],item[0]))
    for key,value in sorted_counter:
        print(f"{key}:{value}")



freq_anal("python is powerful but python is currently new to me")
