word = "metalica"
heal = 8

Question = [element for element in word]

Cevaplar = []
tuple(Cevaplar)
print("Oyuna Hoşgeldin")
print("Kelimeyi Tahmin Et!!")
print(f"Kelimenin Uzunluğu {len(word)}")
while heal >= 0:
    Answer = input()
    if Answer in Question:
        print(f"{Answer} içinde ve sırası {Question.index(Answer)+1}")
        Cevaplar.append(Answer)
        Cevaplar.append(Question.index(Answer) + 1)
        print(Cevaplar)

    else:
        heal -= 1
        if heal == 0:
            print("Game Over")
            exit()

