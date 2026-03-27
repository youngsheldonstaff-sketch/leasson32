class flashcard:
    def __init__(self,word,meaning):
        self.word = word
        self.meaning = meaning


    def __str__(self):
        return f"{self.word}({self.meaning})"
    
flash = []

print("----welcome to flashcard maker----")

while (True):
    word = input("enter the word: ")
    meaning = input("enter deffination: ")
    flash.append (flashcard(word,meaning))
    conti = int(input("0 = continue,1 = end"))
    if conti:
        break
    
print("your flashcards:")

for i in flash:
    print(">",i)


