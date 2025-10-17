class Robot:

    # Bu sınıf bir robotu simgeler.
    # Ozellikleri: ad,pil seviyesi ve durumu
    # Metotlari: sarj etmek, hareket etmek ve durum raporu.

    def __init__(self,ad,pil_seviyesi=100):
        self.ad = ad
        self.pil_seviyesi = pil_seviyesi
        self.durum = "beklemede"
        print(f"{self.ad} adinda bir robot olusturuldu. Pil: %{self.pil_seviyesi}")

    def sarj_et(self):
        self.durum = "sarj oluyor."
        self.pil_seviyesi = 100
        print(f"{self.ad} sarj ediliyor. pil simdi %100")
        self.durum = "beklemede"

    def hareket_et(self,yon,mesafe):
        if self.pil_seviyesi<10:
            print(f"pil cok zayif. {self.ad} hareket edemiyor sarj edin")
            return
        
        self.durum = f"{yon} yonunde hareket ediyor"
        print(f"{self.ad}, {yon} yonune {mesafe} metre hareket ediyor.")
        self.pil_seviyesi -= 10
        self.durum = "beklemede"
        print(f"Hareket tamamlandi. Kalan pil: %{self.pil_seviyesi}")

    def durum_raporu(self):
        print(f"--- Rapor: {self.ad} ---")
        print(f"  pil seviyesi: %{self.pil_seviyesi}")
        print(f"   anlik durum : {self.durum}")
        print("---------------------------------------------------")

