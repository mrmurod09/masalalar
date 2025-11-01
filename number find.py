import random
def son_topish():
    raqamlar_10 = list(range(1,10))
    raqam = random.choice(raqamlar_10)
    sanash = 1
    while True:
        taxmin = int(input("men oylagan raqamni top: "))
        if taxmin == raqam:
            print(f"{sanash} - urinishda topdingiz")
            break
        else:
            sanash +=1
            print("yana urinib koring")
    javob1 = input("son oyladingizmi?(ha/yoq")
    if javob1 == "1":
        sanash_k = 1
    while True:
        son = random.choice(raqamlar_10)
        print(son)
        javob = input("men topgan son togrimi(yes/no)")
        if javob == 'yes':
            print(f"{sanash_k}-urunishda")
            break
        else:
            sanash_k+=1
            raqamlar_10.remove(son)
            print("yana urinib kor")
    if sanash==sanash_k:
         print("durrang")
    elif sanash>sanash_k:
         print("kompyuter yutdi")
    else:
         print("siz yutdingiz")
son_topish()
                    
