while True:
    print("sepet ve indirim kodu hesaplama modulune gitmek icin 1 e basiniz")
    print("sistem durum raporuna gitmek icin 2 ye basiniz")
    print("durmak icin 3 e basiniz")
    basilan_sayi=int(input("").strip())
    if basilan_sayi==1:
        sepet_tutari=int(input("sepet tutarini girin:"))
        if sepet_tutari>=100:
            indirim_tutari=(sepet_tutari*10)/100
            print(f"indiriminiz:{indirim_tutari}")
    elif basilan_sayi==2:
        print("sistemde herhangi bir sorun yok")
    elif basilan_sayi==3:
        break
    else:
        print("boyle bir sayi yok")

        
