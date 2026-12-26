import random

sayi = random.randint(1, 10)
tahmin_hakki=3

while tahmin_hakki>0:
	tahmin=int(input("tahimininizi girin:"))
	if tahmin==sayi:
		print("doğru tahmin")
	elif tahmin!=sayi:
	    tahmin_hakki=tahmin_hakki-1
	    print("yanlış tahmin")
print("tahmin hakkınız bitti doğru sayı:", sayi)


	