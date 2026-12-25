kullanici_turu=input("Kullanıcı rolünü giriniz:")
guvenlik_derecesi=int(input("Güvenlik derecesini giriniz:"))
temiz_kullanici_turu=kullanici_turu.lower()

if temiz_kullanici_turu=="yönetici":
    print("Direkt tam erişimli giriş yaptınız")
elif temiz_kullanici_turu=="kullanıcı":
    if guvenlik_derecesi>=3:
        print("Yönetici olmadan düşük erişimli giriş yaptınız")
    else:
        print("Giriş yapamazsınız")
else:
    print("Böyle bir rol yoktur")
