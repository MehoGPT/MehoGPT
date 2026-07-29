# MehoGPT 🤖

MehoGPT — Python ilə yazılmış, qayda-əsaslı (rule-based) Azərbaycan dilli çat botudur. Sadə açar söz uyğunluğu ilə işləyir və müxtəlif əyləncəli, faydalı funksiyalara malikdir.

## Xüsusiyyətlər

- 💬 Salamlaşma, hal-əhval soruşma, motivasiya mesajları
- 🧠 Elm, kosmos, texnologiya haqqında məlumatlar
- 🎵 YouTube-dan mahnı axtarıb avtomatik açma
- 🔍 Google, Wikipedia və YouTube-da axtarış
- ♟️ Şahmat, ○/X (tic-tac-toe), Domino, Şaşki (checkers) — minimax alqoritmi ilə AI rəqib
- 🔊 Cavabların səsli oxunması (edge-tts ilə)
- 🧾 Söhbətdən öyrənmə — bilmədiyi sualların cavabını soruşub yaddaşda saxlayır
- 🎲 Daş-qayçı-kağız oyunu
- 🔑 Random şifrə generatoru
- 🇦🇿 🇹🇷 Azərbaycan və Türkiyə himnlərini göstərmə

## Quraşdırma

```bash
git clone https://github.com/istifadeci-adin/MehoGPT.git
cd MehoGPT
pip install -r requirements.txt
```

## İşə salma

```bash
python mehogpt.py
```

Sonra terminalda sualını yaz və Enter bas.

## İstifadə nümunələri

```
Sual: salam
Sual: azərbaycanın himnini göstər
Sual: mahnı oxut
Sual: gəl şahmat oynayaq
Sual: mənə şifrə yarat
```

## Tələblər

- Python 3.9+
- `requirements.txt`-də qeyd olunan kitabxanalar

## Qeyd

Bot hər söhbətdən öyrənir — bilmədiyi bir sualla qarşılaşdıqda düzgün cavabı soruşur və `MehoGPT_Yaddas.txt` faylında saxlayır ki, bir daha eyni sualı bilsin.

## Müəllif

Məhəmməd tərəfindən yaradılıb.
