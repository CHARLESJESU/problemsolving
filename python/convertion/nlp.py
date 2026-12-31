import string
from collections import Counter
text = "The quick brown fox jumps over the lazy dog. The dog barks." 
s = text.lower()

s = "".join(ch for ch in s if ch not in string.punctuation)
#here we removed the full stop
print(s)
tokens = s.split() 
word_freq=Counter(tokens)
print(word_freq)
