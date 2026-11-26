from collections import Counter
import re

with(open("inp.txt",'r')) as f:
    text=f.read()
    words=re.findall(r"[A-Za-z]+",text.lower())
    freq=Counter(words)
    m=max(freq.values())
    for word in words:
        if freq[word]==m:
            pattern=r"\b"+word+r"\b"
            text=re.sub(pattern,"Aligarh",text,flags=re.IGNORECASE)
    print(text)
    with(open("out.txt","w")) as file:
        file.write(text)


