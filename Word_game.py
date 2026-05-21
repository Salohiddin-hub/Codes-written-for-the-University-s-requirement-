import random
# words.py fayli sifatida saqlashingiz mumkin
words = [
    "apple", "banana", "computer", "python", "programming", 
    "keyboard", "monitor", "university", "student", "science",
    "algorithm", "system", "logic", "database", "network",
    "mobile", "laptop", "software", "hardware", "process"]
def get_words():
    word_list=random.choice(words)
    return word_list
print(get_words())
words_list=get_words()

def display(user, word):
    
    user_input=""
    for i in words_list:
        
 
    
