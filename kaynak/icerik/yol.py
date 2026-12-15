"""Belirli kayıtlar için önce denenecek üretim yolu (15 Aralık 2026).

gen.py bir kaydı, Whisper'ın tanıdığı İLK yolla üretir. Bazı kayıtlar Whisper'dan geçtiği hâlde başka konuşma tanıma programlarına
(kaynak/ikincigorus.py: Parakeet; ayrıca Moonshine) yanlış duyuluyordu; üç programın da doğru yazdığı yol bulundu ve buraya yazıldı.
gen.py bu yolu planın başına koyar; Whisper yine denetler. Anahtar audiomap.json'daki anahtardır: 'w:<kelime>:f' / 'w:<kelime>:m'
(kelime kaydı, kadın / erkek) ya da 'k:<kalıbın tam metni>'. Değer: (yol, hız) ya da (yol, hız, taşıyıcı sırası); yol gen.py'deki
adlardan biri (doğrudan, noktasız, kesme).

  w:class:m           0,92 hızda üç programdan ikisi "glass" yazıyordu (k yerine g). noktasız 1,05: üçü de "class".
  k:Hi, how are you?  0,92 hızda başta patlamalı bir ses duyuluyordu ("Kai / Tied how are you"). 1,00 hızda üçü de doğru.
  k:Half an hour.     0,92 hızda "T half / Tap an hour"; 0,80'de Whisper bile "Taff an hour" yazdı. 1,00 hızda üçü de doğru.
  k:Go to gate thirteen.  (bonus) 0,92 hızda Parakeet "Gold Gate 13" yazıyordu (zayıf "to" yutuluyor). 1,00 hızda üçü de doğru.
"""
SIRA = {}
K = {}
YOL = {
    'w:class:m': ('noktasız', 1.05),
    'k:Hi, how are you?': ('doğrudan', 1.0),
    'k:Half an hour.': ('doğrudan', 1.0),
    'k:Go to gate thirteen.': ('doğrudan', 1.0),
    # 60 kelimelik ek bölümler (15 Aralık 2026): ikinci program erkek seste "Passboard", "Strayed", "Simple" yazdı, "Key"i hiç yazmadı.
    'w:passport:m': ('noktasız', 0.92),
    'w:straight:m': ('kesme', 1.0, 1),      # üçüncü değer: taşıyıcı cümle (gen.py LEADS[1])
    'w:tip:m': ('noktasız', 1.0),
    'w:key:m': ('kesme', 0.85, 1),
}
