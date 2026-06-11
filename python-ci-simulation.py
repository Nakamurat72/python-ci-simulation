from src.calculator import add

if __name__ == "__main__":
    print("=== Python CI Projesi Başlatılıyor ===")

    # Basit bir test simülasyonu yapalım
    sayi1 = 10
    sayi2 = 20
    sonuc = add(sayi1, sayi2)

    print(f"Hesap Makinesi Modülü Çalışıyor: {sayi1} + {sayi2} = {sonuc}")
    print("======================================")