# Denizanası Ormanı

Karanlık denizde ışıklı bir denizanası süzülüyor. Üstünden geçtiği mercanlar ve çiçekler parlayarak açılıyor.

Python, NumPy ve Pygame ile yazılmış 3D bir parçacık animasyonu. Hazır 3D modeli veya görsel kullanılmadı, sahnedeki her şey kodla çizilen noktalardan oluşuyor.

![Denizanası Ormanı animasyonu](denizanasi.gif)

## Kurulum

```
python -m pip install -r requirements.txt
```

## Çalıştırma

```
python denizanasi.py
```

Çıkmak için pencereyi kapat.

## Nasıl çalışıyor?

- **3D görünüm:** Her noktanın x, y, z konumu var. `ciz` fonksiyonu bunları perspektif hesabıyla ekrana yerleştiriyor.
- **Şapka:** 16.000 nokta, sinüs dalgasıyla nabız gibi daralıp genişliyor.
- **Kollar:** 22 kolun uçları denizanasının biraz önceki konumunu izliyor, bu yüzden arkadan savruluyor.
- **Mercanlar:** Dallar özyinelemeli (recursive) bir fonksiyonla büyüyor.
- **Çiçekler:** Beş yapraklı şekil kosinüs fonksiyonundan geliyor, denizanası yaklaşınca açılıyor.
- **Parlama:** Görüntü küçültülüp büyütülerek bulanıklaştırılıyor ve asıl görüntünün üstüne ekleniyor.

## Kullanılanlar

- Python 3.12
- NumPy
- Pygame
