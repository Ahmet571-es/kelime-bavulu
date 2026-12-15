# Kelime Bavulu

Konuşmada en çok lazım olan 510 İngilizce kelime: sesli, okunuşlu, kalıp içinde; ezberletene kadar tekrarla.
Yurt dışına gidecek, İngilizcesi sıfır ya da çok az olanlar için telefon uygulaması.

- Adres: https://ahmet571-es.github.io/kelime-bavulu/ (510 kelimenin hepsi hazır: 34 seviye + 3 bonus bölüm)
- Plan ve durum: [PLAN.md](PLAN.md)
- 510 kelime, 34 seviye, okunuşlarıyla: [LISTE.md](LISTE.md)
- Liste nasıl seçildi: [KAYNAK.md](KAYNAK.md)

Hesap, e-posta ya da kişisel bilgi istemez; hiçbir veri toplamaz.

Kelime listesi şu kaynaklara dayanır (ayrıntı KAYNAK.md'de):
- Browne, C. ve Culligan, B. (2013). *The New General Service List – Spoken* (sürüm 1.2). CC BY-SA 4.0.
- Brysbaert, M. ve New, B. (2009). SUBTLEX-US. *Behavior Research Methods*, 41(4), 977–990.

Türetilmiş kelime listesi (`veri/liste.json`, `LISTE.md`) NGSL-Spoken'ın lisansı gereği CC BY-SA 4.0 ile yayınlanır.

Sesler insan kaydı değildir: Kokoro yapay ses motoruyla (Amerikan okunuşu; kadın sesi af_heart, erkek sesi am_michael) üretildi,
her kayıt Whisper konuşma tanımayla ve fonem karşılaştırmasıyla denetlendi.

Uygulamanın kaynakları ve araçları `kaynak/` altında (derleme: `python3 kaynak/build.py`; ayrıntı PLAN.md bölüm 8.3).
