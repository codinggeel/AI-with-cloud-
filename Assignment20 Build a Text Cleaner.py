import string
stopwords = ["is", "the", "and", "in", "to", "a"]

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    words = text.split()
    words = [w for w in words if w not in stopwords]
    return " ".join(words)

sample = "This is a SIMPLE text, with punctuation!"
print(clean_text(sample))