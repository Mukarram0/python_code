from collections import Counter
with(open("inp.txt","r"))as f:
    text=f.read().lower()
    vowels=Counter(ch for ch in text if ch in "aeiou")
    frequent=Counter(ch for ch in text if ch.isdigit() or ch.isalpha())
    print(vowels)
    m=max(vowels.values())
    m_ch=max(frequent.values())
    for ch in vowels:
        if vowels[ch]==m:
            print(ch,m)
    for ch in frequent:
        if frequent[ch]==m_ch:
            print(ch,m_ch)
    print(frequent)