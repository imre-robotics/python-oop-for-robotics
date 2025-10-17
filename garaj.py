# Baska bir dosyadan (robot.py) robot sınıfını iceri aktariyoruz.
from robot import Robot

print("Garaj simülasyonu baslatildi.")

# Robot sinifindan iki farkli (instance) olusturalim.
robot_asistan = Robot("Asistan-01")
robot_yukleyici = Robot("Yukleyici-R2",pil_seviyesi=50)

# Robotlarımıza komutlar verelim.
robot_asistan.hareket_et("ileri",5)
robot_yukleyici.durum_raporu()
robot_yukleyici.hareket_et("geri",10)
robot_yukleyici.hareket_et("saga",2)
robot_yukleyici.hareket_et("sola",3)

robot_yukleyici.durum_raporu()
robot_yukleyici.hareket_et("ileri",4)
robot_yukleyici.sarj_et()
robot_yukleyici.hareket_et("ileri",4)

print("\nGaraj simülasyonu tamamlandi.")
