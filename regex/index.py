import re

pattern = re.compile('motif')

chaine = 'Je suis une chaîne de caractères contenant un motif plusieurs fois et motif'

# res = pattern.search(chaine)

# print(res.span())
# print(res.start())
# print(res.end())
# print(res.group())
# print(res.string)


res = pattern.findall(chaine)

print(res)

# common functions

# re.search(pattern, string)
# re.findall(pattern, string)
# re.sub(pattern, replacement,string)

text = "Contact me at 261-038-29-106-67"
digits = re.findall(r"\d+", text)
print(digits)

updated_texte = re.sub(r"\d", "X" , text)
print(updated_texte)


# Exercice : supprimer pontuation indeserable 

def clean_text(text):
    # Remove punctuation
    text = re.sub(r"[^\w\s]", "", text)
    # Remove extra spaces
    text = " ".join(text.split())
    
    return text.lower()

input_text = "    Programming, Python. ?? #!!!! Master Class"
cleaned_text = clean_text(input_text)
print(cleaned_text)

