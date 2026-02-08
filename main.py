#   Görev 1: Sadece 2 satır ile
#   *
#   **
#   ***
#   ****
#   *****
#   çıktısını almak için gereken kodu yazınız. (ben tek satırda yazdım)
#   Kod ⬇️ aşağıda ⬇️

print("*\n**\n***\n****\n*****")


#  Görev 2: Kullanıcıdan adını girmesini isteyen ve ardından bunu yıldız işaretlerinden oluşan bir çerçeve içinde görüntüleyen bir uygulama yazın.
#  İşte uygulamanın çıktısının bir örneği

isim = input("Adınızı girin: ")

# İsmin uzunluğuna göre kenar boşluklarını ve toplam genişliği hesaplayalım
uzunluk = len(isim)
genislik = uzunluk + 6  # Kenarlardaki boşluklar ve yıldızlar için pay

# Çerçeveyi oluşturma
print("*" * genislik)
print("*" + " " * (genislik - 2) + "*")
print("*  " + isim + "  *")
print("*" + " " * (genislik - 2) + "*")
print("*" * genislik)
