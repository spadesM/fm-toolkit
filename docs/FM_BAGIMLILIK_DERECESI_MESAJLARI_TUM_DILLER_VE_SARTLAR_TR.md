# Football Manager Bağımlılık Derecesi (`GameDedicationFactor`) Mesajları — Tüm 27 Kademe, Tetiklenme Şartları ve 21 Resmi Dil Karşılıkları

Bu doküman, `fm_Data/Plugins/x86_64/game_plugin.dll` (`VA 0x1801a4830 .. 0x1801a4bda`, dosya ofseti `0x1a3c30 .. 0x1a3fda`) içerisindeki `GetAddictivenessRatingString` fonksiyonunun x86-64 makine kodu tersine mühendisliği ve `data/game_simulation/languages.fmf` (`*.ltc`) dil arşivlerinin doğrudan ayrıştırılmasıyla oluşturulmuştur.

## 1. Nerede ve Nasıl Çalışır? (Motor & UI Bağlamı)

- **Motor Özelliği (Property Name):** `GameDedicationFactor` (FourCC: `'136 '` / `0x31333620`, UI Bağlamı: `game.GameDedicationFactor`)
- **İlişkili Süre Özelliği:** `GameTime` (FourCC: `'123 '` / `0x31323320`, UI Bağlamı: `game.GameTime` — `VA 0x1801a4be0` fonksiyonu ile `[%number#1] Gün, [%number#1] Saat, [%number#1] Dakika` biçiminde formatlanır)
- **Çağrıldığı 2 Nokta (`game_plugin.dll`):**
  1. **Kayıtlı Oyun Yükleme / Kayıt Kartı Özeti (`SaveGameSummaryReference`, `EntityId = 0x73677375` — `VA 0x18034b6cb`):** Kayıt dosyasının (`.fm`) başlık özetindeki `+0x44C` ofsetinde tutulan 32-bit `total_seconds` (toplam oynama süresi, saniye) değerini okur ve oyun yüklenirken / kayıt seçilirken ilgili mesajı gösterir.
  2. **Oyun İçi Oyun Durumu Ekranı (`GameReference` — `VA 0x18018d1b3`):** Aktif kariyerin toplam oynama süresini saniye cinsinden alıp **Oyun Durumu (Game Status)** ekranında **Bağımlılık Derecesi (Addictiveness Rating)** satırında gösterir.

## 2. Decompile Edilmiş C++ Algoritması (`VA 0x1801a4830`)

```cpp
// game_plugin.dll @ VA 0x1801a4830 (raw offset 0x1a3c30)
// Parametre: int32_t total_seconds (Kayıtlı oyunun toplam açık kalma / oynanma süresi - saniye)
uint32_t GetAddictivenessRatingStringId(int32_t total_seconds) {
    if ((uint32_t)(total_seconds + 86399) < 172799u) // -86399 <= total_seconds < 86400 (< 1 Gün)
        return 0x10037AD1; // "Maç Eksiği Var" / "Lacks Match Practice"

    if (total_seconds >= 8726400) return 0x1003B5CF; // >= 101 Gün (2.424+ saat)
    if (total_seconds >= 4406400) return 0x1003B5D0; // 51 .. 100 Gün (1.224 .. <2.424 saat)
    if (total_seconds >= 3974400) return 0x1003B5D1; // 46 .. 50 Gün  (1.104 .. <1.224 saat)
    if (total_seconds >= 3542400) return 0x1003B5D2; // 41 .. 45 Gün  (984 .. <1.104 saat)
    if (total_seconds >= 3110400) return 0x1003B5D3; // 36 .. 40 Gün  (864 .. <984 saat)
    if (total_seconds >= 2678400) return 0x1003B5D4; // 31 .. 35 Gün  (744 .. <864 saat)
    if (total_seconds >= 2246400) return 0x1003B5D5; // 26 .. 30 Gün  (624 .. <744 saat)
    if (total_seconds >= 1814400) return 0x1003B5D6; // 21 .. 25 Gün  (504 .. <624 saat)
    if (total_seconds >= 1641600) return 0x1003B5D7; // 19 .. 20 Gün  (456 .. <504 saat)
    if (total_seconds >= 1468800) return 0x1003B5D8; // 17 .. 18 Gün  (408 .. <456 saat)
    if (total_seconds >= 1296000) return 0x1003B5D9; // 15 .. 16 Gün  (360 .. <408 saat)
    if (total_seconds >= 1123200) return 0x1003B5DA; // 13 .. 14 Gün  (312 .. <360 saat)
    if (total_seconds >=  950400) return 0x1003B5DB; // 11 .. 12 Gün  (264 .. <312 saat)
    if (total_seconds >=  864000) return 0x1003B5DC; // 10. Gün       (240 .. <264 saat)
    if (total_seconds >=  777600) return 0x1003B5DD; // 9. Gün        (216 .. <240 saat)
    if (total_seconds >=  691200) return 0x1005DA99; // 8. Gün        (192 .. <216 saat)
    if ((uint32_t)(total_seconds - 604800) <= 86399u)
        return 0x1003B5DF;                           // 7. Gün        (168 .. <192 saat)

    int32_t days = total_seconds / 86400;
    int32_t rem_day_sec = total_seconds % 86400;

    // 6-6-6 Easter Egg: Tam 6 Gün, 6 Saat, 6 Dakika (540.360 .. 540.419 sn)
    if ((uint32_t)(total_seconds - 518400) <= 86399u &&
        (uint32_t)(rem_day_sec - 21600) <= 3599u &&
        (uint32_t)((rem_day_sec % 3600) - 360) <= 59u) {
        return 0x1003B5E0; // "The number of the beast. I think I'm possessed!"
    }

    if (total_seconds >= 518400) return 0x1003B5E2; // 6. Gün (6g 6s 6d hariç, 144 .. <168 saat)
    if (total_seconds >= 432000) return 0x1003B5E3; // 5. Gün (120 .. <144 saat)
    if (total_seconds >= 345600) return 0x1003B5E4; // 4. Gün (96 .. <120 saat)
    if (total_seconds >= 259200) return 0x1003B5E5; // 3. Gün (72 .. <96 saat)

    // 2 Gün 13+ Saat (61 .. <72 saat): "Git bir üstünü değiştir. Kokmaya başladın artık"
    if ((uint32_t)(total_seconds - 172800) <= 86399u && rem_day_sec >= 46800)
        return 0x1003B5E6;
    if (total_seconds >= 172800) return 0x1003B5E7; // 2 Gün 0..12 Saat (48 .. <61 saat)

    // 1 Gün 13+ Saat (37 .. <48 saat): "Sadece bir maç daha... Valla bak..."
    if ((uint32_t)(total_seconds - 86400) <= 86399u && rem_day_sec >= 46800)
        return 0x1003B5E8;

    return 0x1003B5E9; // 1 Gün 0..12 Saat (24 .. <37 saat): "Eh... Orta derece bağımlı"
}
```

## 3. Tüm 27 Kademenin Özeti (Türkçe & İngilizce ve Tam Şartları)

| # | String ID | Saniye Aralığı (`total_seconds`) | Oyun Süresi (`Gün, Saat, Dakika`) | Toplam Saat | Türkçe (`turkish.ltc`) | İngilizce (`english.ltc`) |
| :-: | :---: | :--- | :--- | :--- | :--- | :--- |
| **1** | `0x10037AD1` | `0 .. 86.399 sn` | `0g 00s 00d .. 0g 23s 59d 59sn` | **< 24 saat (< 1 gün)** | Maç Eksiği Var | Lacks Match Practice |
| **2** | `0x1003B5E9` | `86.400 .. 133.199 sn` | `1g 00s 00d .. 1g 12s 59d 59sn` | **24 .. < 37 saat** | Eh... Orta derece bağımlı | Mildly addicted |
| **3** | `0x1003B5E8` | `133.200 .. 172.799 sn` | `1g 13s 00d .. 1g 23s 59d 59sn` | **37 .. < 48 saat** | "Sadece bir maç daha... Valla bak..." | Just one more match, I promise... |
| **4** | `0x1003B5E7` | `172.800 .. 219.599 sn` | `2g 00s 00d .. 2g 12s 59d 59sn` | **48 .. < 61 saat** | "Oyunu benliğime işledim" | I'm starting to get into this... |
| **5** | `0x1003B5E6` | `219.600 .. 259.199 sn` | `2g 13s 00d .. 2g 23s 59d 59sn` | **61 .. < 72 saat** | Git bir üstünü değiştir. Kokmaya başladın artık | Time to change your underwear |
| **6** | `0x1003B5E5` | `259.200 .. 345.599 sn` | `3g 00s 00d .. 3g 23s 59d 59sn` | **72 .. < 96 saat (3. gün)** | Çamaşırlarını yıkamaya zaman harcama. Ters yüz et. Oyuna devam et. Sağlıklı yaşayıp n'apacaksın ki hem? | Turning your underwear inside out saves on washing |
| **7** | `0x1003B5E4` | `345.600 .. 431.999 sn` | `4g 00s 00d .. 4g 23s 59d 59sn` | **96 .. < 120 saat (4. gün)** | Gerçek menajerler yemek bile yemez! Yürü be aslanım! | Real football managers don't need food |
| **8** | `0x1003B5E3` | `432.000 .. 518.399 sn` | `5g 00s 00d .. 5g 23s 59d 59sn` | **120 .. < 144 saat (5. gün)** | "Yemek yapmaya kasacağıma, internetten sipariş veririm, zaman kaybetmem" | Better order another takeaway pizza |
| **9** | `0x1003B5E2` | `518.400 .. 604.799 sn (540.360..540.419 hariç)` | `6g 00s 00d .. 6g 23s 59d 59sn (6g 06s 06d hariç)` | **144 .. < 168 saat (6. gün)** | Arada yemek ye. Oyun oynamaya devam etmen için gerekiyor diye söyledim hani | Remember, eating gives you the strength to keep on playing |
| **10** | `0x1003B5E0` | `540.360 .. 540.419 sn (Easter Egg: 6-6-6)` | `6g 06s 06d 00sn .. 6g 06s 06d 59sn` | **Tam 150 saat 6 dakika (6g 6s 6d)** | "Kendimi kontrol edemiyorum. Oyun beni kontrol ediyor!" | The number of the beast. I think I'm possessed! |
| **11** | `0x1003B5DF` | `604.800 .. 691.199 sn` | `7g 00s 00d .. 7g 23s 59d 59sn` | **168 .. < 192 saat (7. gün)** | "Bir hafta" futbol için uzun bir süre demek | A week is a long time in football |
| **12** | `0x1005DA99` | `691.200 .. 777.599 sn` | `8g 00s 00d .. 8g 23s 59d 59sn` | **192 .. < 216 saat (8. gün)** | Uyuyup n'apacaksın ki? Hadi oyuna devam | Sleeping is for wimps |
| **13** | `0x1003B5DD` | `777.600 .. 863.999 sn` | `9g 00s 00d .. 9g 23s 59d 59sn` | **216 .. < 240 saat (9. gün)** | FM dışında başka sorumlulukların da vardır herhalde. Okul gibi veya iş gibi... İkisi de yoksa oynamaya devam et, boş ver | Remember to call your work and ask for more sick leave |
| **14** | `0x1003B5DC` | `864.000 .. 950.399 sn` | `10g 00s 00d .. 10g 23s 59d 59sn` | **240 .. < 264 saat (10. gün)** | Arada sevdiklerini falan ara da merak etmesinler | Remember to call your family and ask for more sick leave |
| **15** | `0x1003B5DB` | `950.400 .. 1.123.199 sn` | `11g 00s 00d .. 12g 23s 59d 59sn` | **264 .. < 312 saat (11-12. gün)** | Artık bir Football Manager uzmanı sayılırsın | I am now a Football Manager expert |
| **16** | `0x1003B5DA` | `1.123.200 .. 1.295.999 sn` | `13g 00s 00d .. 14g 23s 59d 59sn` | **312 .. < 360 saat (13-14. gün)** | Football Manager oynadığını öz geçmişine ekleyebilirsin artık | I think I should include Football Manager on my CV |
| **17** | `0x1003B5D9` | `1.296.000 .. 1.468.799 sn` | `15g 00s 00d .. 16g 23s 59d 59sn` | **360 .. < 408 saat (15-16. gün)** | Şu oyuna gösterdiğin ilgiyi derslerine gösterseydin... | No-one can accuse you of lacking commitment |
| **18** | `0x1003B5D8` | `1.468.800 .. 1.641.599 sn` | `17g 00s 00d .. 18g 23s 59d 59sn` | **408 .. < 456 saat (17-18. gün)** | Biraz da kız arkadaşınla ilgilen. Varsa tabii... | Your relationship has now expired |
| **19** | `0x1003B5D7` | `1.641.600 .. 1.814.399 sn` | `19g 00s 00d .. 20g 23s 59d 59sn` | **456 .. < 504 saat (19-20. gün)** | Aslında bu oyunu ben istediğim an bırakırım. Hatta şu an bile bırakırım. Ama istemiyorum yani... | I can give up this game whenever I like. I just don't want to yet... |
| **20** | `0x1003B5D6` | `1.814.400 .. 2.246.399 sn` | `21g 00s 00d .. 25g 23s 59d 59sn` | **504 .. < 624 saat (21-25. gün)** | Bu oyun bi' harika dostum | This is my life and I'll do what I want with it |
| **21** | `0x1003B5D5` | `2.246.400 .. 2.678.399 sn` | `26g 00s 00d .. 30g 23s 59d 59sn` | **624 .. < 744 saat (26-30. gün)** | Biraz dik otur, kamburun çıkmasın | Repetitive Strain Injury anyone? |
| **22** | `0x1003B5D4` | `2.678.400 .. 3.110.399 sn` | `31g 00s 00d .. 35g 23s 59d 59sn` | **744 .. < 864 saat (31-35. gün)** | Aslında oyun bağımlılık falan yaratmadı. Ben oynamayı bırakamıyorum sadece. Hepsi bu... | It's not really addictive. I just can't stop playing... |
| **23** | `0x1003B5D3` | `3.110.400 .. 3.542.399 sn` | `36g 00s 00d .. 40g 23s 59d 59sn` | **864 .. < 984 saat (36-40. gün)** | Arada insan içine çıkmayı dene. İnsan içine çıkmak derken feysbuk, tivitır falan değil. Kanlı, canlı insanlarla konuşmayı dene | It's been a while since I've had any human contact |
| **24** | `0x1003B5D2` | `3.542.400 .. 3.974.399 sn` | `41g 00s 00d .. 45g 23s 59d 59sn` | **984 .. < 1.104 saat (41-45. gün)** | İnsan olduğunu hatırla. Arada gez, toz | What are humans? |
| **25** | `0x1003B5D1` | `3.974.400 .. 4.406.399 sn` | `46g 00s 00d .. 50g 23s 59d 59sn` | **1.104 .. < 1.224 saat (46-50. gün)** | Sırf bu bölümde ne yazacak diye oyunu tatil moduna getirerek oynadın, değil mi? | You just put the game on holiday to see these messages, didn't you? |
| **26** | `0x1003B5D0` | `4.406.400 .. 8.726.399 sn` | `51g 00s 00d .. 100g 23s 59d 59sn` | **1.224 .. < 2.424 saat (51-100. gün)** | Ben aslında yoğum, yoğ. Sen sağdan devam et... | Nothing to see here, move along... |
| **27** | `0x1003B5CF` | `>= 8.726.400 sn` | `>= 101g 00s 00d 00sn` | **>= 2.424 saat (101+ gün)** | Sports Interactive'teki herkes seni tebrik ediyor. Bu kadar yapabileceğini hiç düşünmemiştik | Congratulations from everyone at Sports Interactive. We never thought you'd make it this far |

---

## 4. Kademe Kademe Tüm 21 Resmi Dilde Tam Metinler

### Kademe 1 — `0x10037AD1` (< 24 saat (< 1 gün) | `0g 00s 00d .. 0g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `total_seconds < 86400 (days == 0)` (`0 .. 86.399 sn`)
- **Türkçe:** `Maç Eksiği Var`
- **İngilizce:** `Lacks Match Practice`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Maç Eksiği Var |
| `english` | İngilizce (UK) | English | Lacks Match Practice |
| `english (us)` | İngilizce (ABD) | English (US) | Lacks Match Practice |
| `german` | Almanca | Deutsch | Braucht Spielpraxis |
| `spanish` | İspanyolca | Español | Le falta jugar partidos |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Le falta jugar partidos |
| `french` | Fransızca | Français | Manque de rythme |
| `italian` | İtalyanca | Italiano | Manca del ritmo partita |
| `portuguese` | Portekizce | Português | Falta Ritmo de Jogo |
| `dutch` | Felemenkçe | Nederlands | Mist wedstrijdritme |
| `polish` | Lehçe | Polski | Brak ogrania |
| `greek` | Yunanca | Ελληνικά | Του Λείπει Αγωνιστική Δράση |
| `russian` | Rusça | Русский | Отсутствие игровой практики |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | يفتقر إلى لياقة المباريات |
| `danish` | Danca | Dansk | Mangler kamptræning |
| `norwegian` | Norveççe | Norsk | Mangler kamptrening |
| `swedish` | İsveççe | Svenska | Saknar matchträning |
| `indonesian` | Endonezce | Bahasa Indonesia | Kurang Latihan Pertandingan |
| `japanese` | Japonca | 日本語 | 実戦経験不足 |
| `korean` | Korece | 한국어 | 실전 경험이 부족함 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 缺乏比赛磨炼 |

### Kademe 2 — `0x1003B5E9` (24 .. < 37 saat | `1g 00s 00d .. 1g 12s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `days == 1 && rem_day_sec < 46800 (hours < 13)` (`86.400 .. 133.199 sn`)
- **Türkçe:** `Eh... Orta derece bağımlı`
- **İngilizce:** `Mildly addicted`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Eh... Orta derece bağımlı |
| `english` | İngilizce (UK) | English | Mildly addicted |
| `english (us)` | İngilizce (ABD) | English (US) | Mildly addicted |
| `german` | Almanca | Deutsch | Leicht süchtig |
| `spanish` | İspanyolca | Español | Medianamente adicto |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Medianamente adicto |
| `french` | Fransızca | Français | Moyennement actif |
| `italian` | İtalyanca | Italiano | Moderatamente coinvolto |
| `portuguese` | Portekizce | Português | Ligeiramente viciado |
| `dutch` | Felemenkçe | Nederlands | Licht verslaafd |
| `polish` | Lehçe | Polski | Lekko uzależniony |
| `greek` | Yunanca | Ελληνικά | Ελαφρώς εξαρτημένος |
| `russian` | Rusça | Русский | Слегка пристрастившийся |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | إدمان معتدل للعبة |
| `danish` | Danca | Dansk | Lettere afhængig |
| `norwegian` | Norveççe | Norsk | Littegranne avhengig |
| `swedish` | İsveççe | Svenska | Lätt beroende |
| `indonesian` | Endonezce | Bahasa Indonesia | Agak kecanduan |
| `japanese` | Japonca | 日本語 | ちょっとやりすぎ |
| `korean` | Korece | 한국어 | 살짝 중독된 상태 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 适度上瘾 |

### Kademe 3 — `0x1003B5E8` (37 .. < 48 saat | `1g 13s 00d .. 1g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `days == 1 && rem_day_sec >= 46800 (hours >= 13)` (`133.200 .. 172.799 sn`)
- **Türkçe:** `"Sadece bir maç daha... Valla bak..."`
- **İngilizce:** `Just one more match, I promise...`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | "Sadece bir maç daha... Valla bak..." |
| `english` | İngilizce (UK) | English | Just one more match, I promise... |
| `english (us)` | İngilizce (ABD) | English (US) | Just one more match, I promise... |
| `german` | Almanca | Deutsch | Nur noch ein Spiel, versprochen ... |
| `spanish` | İspanyolca | Español | Solo un partido más, lo prometo... |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Solo un partido más, lo prometo... |
| `french` | Fransızca | Français | Juste un dernier match, c'est promis... |
| `italian` | İtalyanca | Italiano | Solo un'altra partita, promesso... |
| `portuguese` | Portekizce | Português | É só mais um jogo, prometo... |
| `dutch` | Felemenkçe | Nederlands | Nog maar één wedstrijd, echt waar... |
| `polish` | Lehçe | Polski | Jeszcze tylko jeden mecz, obiecuję... |
| `greek` | Yunanca | Ελληνικά | Μόνο έναν ακόμη αγώνα, το υπόσχομαι... |
| `russian` | Rusça | Русский | Еще один матчик, я обещаю... |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | أعدك بأنها أخر مباراة... |
| `danish` | Danca | Dansk | Bare én kamp til, det lover jeg... |
| `norwegian` | Norveççe | Norsk | Bare én kamp til. Helt sant... |
| `swedish` | İsveççe | Svenska | Bara en match till, jag lovar... |
| `indonesian` | Endonezce | Bahasa Indonesia | Cuma satu laga lagi, aku janji... |
| `japanese` | Japonca | 日本語 | あと1試合だけ、約束するから… |
| `korean` | Korece | 한국어 | 딱 한 경기만 더, 맹세코 딱 한 경기만... |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 再打一场就睡，我保证... |

### Kademe 4 — `0x1003B5E7` (48 .. < 61 saat | `2g 00s 00d .. 2g 12s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `days == 2 && rem_day_sec < 46800 (hours < 13)` (`172.800 .. 219.599 sn`)
- **Türkçe:** `"Oyunu benliğime işledim"`
- **İngilizce:** `I'm starting to get into this...`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | "Oyunu benliğime işledim" |
| `english` | İngilizce (UK) | English | I'm starting to get into this... |
| `english (us)` | İngilizce (ABD) | English (US) | I'm starting to get into this... |
| `german` | Almanca | Deutsch | Langsam finde ich rein! |
| `spanish` | İspanyolca | Español | Estoy empezando a cogerle el truco... |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Estoy empezando a entender el truco... |
| `french` | Fransızca | Français | Je commence à m'y habituer... |
| `italian` | İtalyanca | Italiano | Sto iniziando ad appassionarmi... |
| `portuguese` | Portekizce | Português | Estou a começar a apanhar-lhe o jeito... |
| `dutch` | Felemenkçe | Nederlands | Ik krijg de smaak te pakken... |
| `polish` | Lehçe | Polski | Zaczynam się wkręcać... |
| `greek` | Yunanca | Ελληνικά | Αρχίζω να κολλάω με αύτο... |
| `russian` | Rusça | Русский | Блин, я подсел на это... |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | بدأت اعتاد على اللعبة... |
| `danish` | Danca | Dansk | Jeg begynder at få fornemmelsen for det her... |
| `norwegian` | Norveççe | Norsk | Jeg begynner å få taket på dette... |
| `swedish` | İsveççe | Svenska | Jag börjar komma in i det här nu... |
| `indonesian` | Endonezce | Bahasa Indonesia | Aku mulai menikmati ini... |
| `japanese` | Japonca | 日本語 | ここが沼の入り口… |
| `korean` | Korece | 한국어 | 서서히 풋볼 매니저에 사로잡혀가는 중... |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 发现自己开始驾轻就熟了... |

### Kademe 5 — `0x1003B5E6` (61 .. < 72 saat | `2g 13s 00d .. 2g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `days == 2 && rem_day_sec >= 46800 (hours >= 13)` (`219.600 .. 259.199 sn`)
- **Türkçe:** `Git bir üstünü değiştir. Kokmaya başladın artık`
- **İngilizce:** `Time to change your underwear`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Git bir üstünü değiştir. Kokmaya başladın artık |
| `english` | İngilizce (UK) | English | Time to change your underwear |
| `english (us)` | İngilizce (ABD) | English (US) | Time to change your underwear |
| `german` | Almanca | Deutsch | Zeit, die Unterwäsche zu wechseln |
| `spanish` | İspanyolca | Español | Parece que es el momento de cambiarte tu ropa interior |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Parece que es el momento de cambiarte tu ropa interior. |
| `french` | Fransızca | Français | Il est temps de changer vos sous-vêtements |
| `italian` | İtalyanca | Italiano | È ora di cambiarsi la biancheria |
| `portuguese` | Portekizce | Português | Está na altura de mudar de roupa interior |
| `dutch` | Felemenkçe | Nederlands | Tijd om schoon ondergoed aan te trekken |
| `polish` | Lehçe | Polski | Pora zmienić bieliznę |
| `greek` | Yunanca | Ελληνικά | Έλα, καιρός να αλλάξεις εσώρουχο |
| `russian` | Rusça | Русский | Пора тебе, дружок, помыться и сменить трусы |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | حان وقت تغيير ملابسك الداخلية |
| `danish` | Danca | Dansk | På tide at skifte undertøj |
| `norwegian` | Norveççe | Norsk | På tide å bytte undertøy |
| `swedish` | İsveççe | Svenska | Dags att byta underkläder |
| `indonesian` | Endonezce | Bahasa Indonesia | Saatnya ganti celana dalammu |
| `japanese` | Japonca | 日本語 | そろそろ着替えるのはどうでしょう |
| `korean` | Korece | 한국어 | 속옷을 갈아입을 때가 되었습니다 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 该换内衣了吧，都有味儿了... |

### Kademe 6 — `0x1003B5E5` (72 .. < 96 saat (3. gün) | `3g 00s 00d .. 3g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `259200 <= total_seconds < 345600 (days == 3)` (`259.200 .. 345.599 sn`)
- **Türkçe:** `Çamaşırlarını yıkamaya zaman harcama. Ters yüz et. Oyuna devam et. Sağlıklı yaşayıp n'apacaksın ki hem?`
- **İngilizce:** `Turning your underwear inside out saves on washing`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Çamaşırlarını yıkamaya zaman harcama. Ters yüz et. Oyuna devam et. Sağlıklı yaşayıp n'apacaksın ki hem? |
| `english` | İngilizce (UK) | English | Turning your underwear inside out saves on washing |
| `english (us)` | İngilizce (ABD) | English (US) | Turning your underwear inside out saves on washing |
| `german` | Almanca | Deutsch | Die Unterwäsche umdrehen spart einmal den Gang zur Waschmaschine! |
| `spanish` | İspanyolca | Español | Si le das la vuelta a tu ropa interior te ahorrarás el lavarla |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Si le das la vuelta a tu ropa interior, te ahorrarás lavarla. |
| `french` | Fransızca | Français | Gagnez du temps en lessive : retournez vos sous-vêtements |
| `italian` | İtalyanca | Italiano | Girati le mutande al contrario! Risparmi un lavaggio |
| `portuguese` | Portekizce | Português | Se virar a roupa interior do avesso não precisa de lavá-la tantas vezes |
| `dutch` | Felemenkçe | Nederlands | Als je je ondergoed binnenstebuiten aantrekt, hoef je het niet te wassen |
| `polish` | Lehçe | Polski | Odwracając bieliznę na drugą stronę zaoszczędzisz czas na pranie |
| `greek` | Yunanca | Ελληνικά | Αν γυρίσεις το μέσα έξω στο εσώρουχο θα σε γλυτώσει χρόνο από το να πας να το πλύνεις |
| `russian` | Rusça | Русский | Если вывернуть трусы наизнанку, можно сэкономить на стирке |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | ارتداء الملابس الداخلية من الجهة الأخرى يوفر عليك الغسيل |
| `danish` | Danca | Dansk | Du kan spare på tøjvasken ved at vende vrangen ud på dit undertøj |
| `norwegian` | Norveççe | Norsk | Hvis du vrenger undertøyet slipper du å vaske så ofte |
| `swedish` | İsveççe | Svenska | Att vända dina underkläder ut och in gör så att man inte behöver tvätta dem |
| `indonesian` | Endonezce | Bahasa Indonesia | Membalik celana dalam bisa menghemat cucian |
| `japanese` | Japonca | 日本語 | 洗濯の時間も惜しければ、下着を裏返しに |
| `korean` | Korece | 한국어 | 빨래할 시간을 아끼고 싶으면 속옷을 뒤집어 입으세요 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 把内衣翻过来穿吧，可以多玩几分钟《足球经理》呢 |

### Kademe 7 — `0x1003B5E4` (96 .. < 120 saat (4. gün) | `4g 00s 00d .. 4g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `345600 <= total_seconds < 432000 (days == 4)` (`345.600 .. 431.999 sn`)
- **Türkçe:** `Gerçek menajerler yemek bile yemez! Yürü be aslanım!`
- **İngilizce:** `Real football managers don't need food`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Gerçek menajerler yemek bile yemez! Yürü be aslanım! |
| `english` | İngilizce (UK) | English | Real football managers don't need food |
| `english (us)` | İngilizce (ABD) | English (US) | Real soccer coaches don't need food |
| `german` | Almanca | Deutsch | Wahre Trainer brauchen keine Nahrung! |
| `spanish` | İspanyolca | Español | Los mánager de fútbol auténticos no necesitan comida |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Los mánager de fútbol auténticos no necesitan comida. |
| `french` | Fransızca | Français | Un vrai entraîneur n'a pas besoin de se nourrir |
| `italian` | İtalyanca | Italiano | I veri allenatori di Football Manager non hanno bisogno di mangiare |
| `portuguese` | Portekizce | Português | Os verdadeiros treinadores de futebol não precisam de comer |
| `dutch` | Felemenkçe | Nederlands | Echte voetbalmanagers hebben geen voedsel nodig |
| `polish` | Lehçe | Polski | Prawdziwy menedżer nie musi jeść |
| `greek` | Yunanca | Ελληνικά | Οι πραγματικοί προπονητές δεν χρειάζονται φαγητό |
| `russian` | Rusça | Русский | Настоящие футбольные менеджеры не нуждаются в еде |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | لا يحتاج المديرون الفنيون الحقيقيون إلى الطعام |
| `danish` | Danca | Dansk | Ægte fodbold-managere behøver ikke mad |
| `norwegian` | Norveççe | Norsk | Ekte fotballmanagere trenger ikke mat |
| `swedish` | İsveççe | Svenska | Riktiga fotbollmanagers behöver inte äta |
| `indonesian` | Endonezce | Bahasa Indonesia | Manajer sepak bola sejati tidak butuh makan |
| `japanese` | Japonca | 日本語 | 本物の監督は食べなくてもがんばれる |
| `korean` | Korece | 한국어 | 식사 따윈 안 해도 돼. 진짜 감독들이 뭐 먹는 거 봤어? |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 真正的教练，是不需要吃饭的! |

### Kademe 8 — `0x1003B5E3` (120 .. < 144 saat (5. gün) | `5g 00s 00d .. 5g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `432000 <= total_seconds < 518400 (days == 5)` (`432.000 .. 518.399 sn`)
- **Türkçe:** `"Yemek yapmaya kasacağıma, internetten sipariş veririm, zaman kaybetmem"`
- **İngilizce:** `Better order another takeaway pizza`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | "Yemek yapmaya kasacağıma, internetten sipariş veririm, zaman kaybetmem" |
| `english` | İngilizce (UK) | English | Better order another takeaway pizza |
| `english (us)` | İngilizce (ABD) | English (US) | Better order another takeaway pizza |
| `german` | Almanca | Deutsch | Besser noch mal beim Pizza-Taxi anrufen! |
| `spanish` | İspanyolca | Español | Mejor llamas para encargar otra pizza |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Mejor llamas para encargar otra pizza. |
| `french` | Fransızca | Français | Il ne reste plus qu'à commander une autre pizza |
| `italian` | İtalyanca | Italiano | Meglio ordinare un'altra pizza |
| `portuguese` | Portekizce | Português | É melhor encomendar mais uma pizza |
| `dutch` | Felemenkçe | Nederlands | Dat wordt weer een pizzaatje bestellen |
| `polish` | Lehçe | Polski | Lepiej zamów kolejną pizzę |
| `greek` | Yunanca | Ελληνικά | Παράγγειλε καμιά πίτσα ακόμη |
| `russian` | Rusça | Русский | Эта пицца уже протухла, лучше закажи другую |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | من الأفضل أن أطلب بيتزا أخرى |
| `danish` | Danca | Dansk | Du må hellere ringe efter en pizza mere |
| `norwegian` | Norveççe | Norsk | Du får bestille enda en pizza på døra |
| `swedish` | İsveççe | Svenska | Jösses, jag måste nog beställa hemkörning av ännu en pizza |
| `indonesian` | Endonezce | Bahasa Indonesia | Lebih baik pesan pizza lagi |
| `japanese` | Japonca | 日本語 | ピザの出前をもっと注文しましょう |
| `korean` | Korece | 한국어 | 시간이 아까우면 피자나 주문해서 먹는 게 나을 거 같군요 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 换家外卖吧，都吃腻了 |

### Kademe 9 — `0x1003B5E2` (144 .. < 168 saat (6. gün) | `6g 00s 00d .. 6g 23s 59d 59sn (6g 06s 06d hariç)`)
- **Tetiklenme Şartı (C++):** `518400 <= total_seconds < 604800 && !(6g 6s 6d)` (`518.400 .. 604.799 sn (540.360..540.419 hariç)`)
- **Türkçe:** `Arada yemek ye. Oyun oynamaya devam etmen için gerekiyor diye söyledim hani`
- **İngilizce:** `Remember, eating gives you the strength to keep on playing`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Arada yemek ye. Oyun oynamaya devam etmen için gerekiyor diye söyledim hani |
| `english` | İngilizce (UK) | English | Remember, eating gives you the strength to keep on playing |
| `english (us)` | İngilizce (ABD) | English (US) | Remember, eating gives you the strength to keep on playing |
| `german` | Almanca | Deutsch | Nicht vergessen: Etwas Essen bringt neue Kraft zum Weiterspielen! |
| `spanish` | İspanyolca | Español | Recuerda, comer te dará fuerzas para seguir jugando |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Recuerda, comer te dará fuerzas para seguir jugando. |
| `french` | Fransızca | Français | N'oubliez pas, manger vous donne la force de continuer à jouer |
| `italian` | İtalyanca | Italiano | Ricordati che mangiare ti dà la forza per continuare a giocare |
| `portuguese` | Portekizce | Português | Lembre-se, comer dá-lhe forças para continuar a jogar |
| `dutch` | Felemenkçe | Nederlands | Niet vergeten: eten geeft je de kracht om door te gaan |
| `polish` | Lehçe | Polski | Pamiętaj, musisz jeść, żeby mieć siłę do grania |
| `greek` | Yunanca | Ελληνικά | Θυμήσου, το φαγητό σου δίνει ενέργεια για να συνεχίζεις να παίζεις |
| `russian` | Rusça | Русский | Помни! Еда дает тебе силу продолжать игру |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | تذكر أن تناول الطعم يمنحك القوة لمواصلة اللعب |
| `danish` | Danca | Dansk | Husk, at mad giver dig styrke til at fortsætte spillet |
| `norwegian` | Norveççe | Norsk | Husk at når du spiser får du styrke til å fortsette å spille |
| `swedish` | İsveççe | Svenska | Kom ihåg, mat ger dig kraft att fortsätta spela |
| `indonesian` | Endonezce | Bahasa Indonesia | Ingat, makan memberimu tenaga untuk terus bermain |
| `japanese` | Japonca | 日本語 | 元気にゲームをするには食事も大切ですよ |
| `korean` | Korece | 한국어 | 명심하라, 먹어야 살 수 있다 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 提醒注意，进食有助于保持更好的体力以供连续作战 |

### Kademe 10 — `0x1003B5E0` (Tam 150 saat 6 dakika (6g 6s 6d) | `6g 06s 06d 00sn .. 6g 06s 06d 59sn`)
- **Tetiklenme Şartı (C++):** `days == 6 && hours == 6 && minutes == 6` (`540.360 .. 540.419 sn (Easter Egg: 6-6-6)`)
- **Türkçe:** `"Kendimi kontrol edemiyorum. Oyun beni kontrol ediyor!"`
- **İngilizce:** `The number of the beast. I think I'm possessed!`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | "Kendimi kontrol edemiyorum. Oyun beni kontrol ediyor!" |
| `english` | İngilizce (UK) | English | The number of the beast. I think I'm possessed! |
| `english (us)` | İngilizce (ABD) | English (US) | The number of the beast. I think I'm possessed! |
| `german` | Almanca | Deutsch | Die Zahl des Teufels. Ich bin besessen! |
| `spanish` | İspanyolca | Español | El número de la bestia. ¡Creo que estoy poseído! |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | El número de la bestia. ¡Creo que estoy poseído! ¡Ayuda! |
| `french` | Fransızca | Français | Le nombre de la bête. Je dois être possédé! |
| `italian` | İtalyanca | Italiano | Il numero del diavolo. Penso di essere posseduto! |
| `portuguese` | Portekizce | Português | O número da besta. Acho que estou possuído! |
| `dutch` | Felemenkçe | Nederlands | Het getal van het beest. Volgens mij ben ik bezeten! |
| `polish` | Lehçe | Polski | Oto jest numer bestii. Chyba jestem opętany! |
| `greek` | Yunanca | Ελληνικά | Ο αριθμός του θηρίου. Νομίζω πως είμαι δαιμονισμένος! |
| `russian` | Rusça | Русский | Число зверя. Я думаю, что я одержим! |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | أقضي وقتًا كثيرًا، وأعتقد أنني مهووس باللعبة! |
| `danish` | Danca | Dansk | Udyrets nummer. Jeg tror, jeg er besat! |
| `norwegian` | Norveççe | Norsk | Djevelens tall. Jeg tror jeg er besatt! |
| `swedish` | İsveççe | Svenska | Djävulens nummer. Jag tror att jag är besatt! |
| `indonesian` | Endonezce | Bahasa Indonesia | Angka iblis. Kurasa aku kerasukan! |
| `japanese` | Japonca | 日本語 | 悪魔の数字666が見える…もしかして呪われた?! |
| `korean` | Korece | 한국어 | 악마의 숫자가 보이기 시작한다. 드디어 미쳐가는가! |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 非人记录啊...我想我是中邪了 |

### Kademe 11 — `0x1003B5DF` (168 .. < 192 saat (7. gün) | `7g 00s 00d .. 7g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `604800 <= total_seconds < 691200 (days == 7)` (`604.800 .. 691.199 sn`)
- **Türkçe:** `"Bir hafta" futbol için uzun bir süre demek`
- **İngilizce:** `A week is a long time in football`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | "Bir hafta" futbol için uzun bir süre demek |
| `english` | İngilizce (UK) | English | A week is a long time in football |
| `english (us)` | İngilizce (ABD) | English (US) | A week is a long time in soccer |
| `german` | Almanca | Deutsch | Eine Woche ist eine lange Zeit im Fußball! |
| `spanish` | İspanyolca | Español | Una semana es mucho tiempo en fútbol |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Una semana es mucho tiempo en fútbol |
| `french` | Fransızca | Français | Une semaine de football, c'est long |
| `italian` | İtalyanca | Italiano | Una settimana è lunga nel calcio |
| `portuguese` | Portekizce | Português | Uma semana é muito tempo em futebol |
| `dutch` | Felemenkçe | Nederlands | De voetbalwereld kan in één week totaal op zijn kop worden gezet |
| `polish` | Lehçe | Polski | W piłce nożnej tydzień to cała wieczność |
| `greek` | Yunanca | Ελληνικά | Μία εβδομάδα είναι πολύς καιρός στο ποδόσφαιρο |
| `russian` | Rusça | Русский | Неделя в футболе - это целая вечность |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | الأسبوع وقت طويل في كرة القدم |
| `danish` | Danca | Dansk | En uge er lang tid inden for fodbold |
| `norwegian` | Norveççe | Norsk | En uke er lang tid i fotballen |
| `swedish` | İsveççe | Svenska | En vecka är en lång tid i fotbollens värld |
| `indonesian` | Endonezce | Bahasa Indonesia | Seminggu itu waktu yang lama dalam sepak bola |
| `japanese` | Japonca | 日本語 | サッカーの世界の一週間は長い |
| `korean` | Korece | 한국어 | 축구를 하기에 일주일은 긴 시간이다 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 踢一场为期一周的球赛是不是太久了些... |

### Kademe 12 — `0x1005DA99` (192 .. < 216 saat (8. gün) | `8g 00s 00d .. 8g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `691200 <= total_seconds < 777600 (days == 8)` (`691.200 .. 777.599 sn`)
- **Türkçe:** `Uyuyup n'apacaksın ki? Hadi oyuna devam`
- **İngilizce:** `Sleeping is for wimps`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Uyuyup n'apacaksın ki? Hadi oyuna devam |
| `english` | İngilizce (UK) | English | Sleeping is for wimps |
| `english (us)` | İngilizce (ABD) | English (US) | Sleeping is for wimps |
| `german` | Almanca | Deutsch | Schlafen ist für Weicheier |
| `spanish` | İspanyolca | Español | Dormir es para perdedores |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Dormir es para perdedores |
| `french` | Fransızca | Français | Dormir, c'est pour les mauviettes |
| `italian` | İtalyanca | Italiano | Dormire è da femminucce |
| `portuguese` | Portekizce | Português | Dormir é para meninos |
| `dutch` | Felemenkçe | Nederlands | Slapen? Wat is dat? |
| `polish` | Lehçe | Polski | Sen jest dla mięczaków |
| `greek` | Yunanca | Ελληνικά | Ο ύπνος είναι για τους αδύναμους |
| `russian` | Rusça | Русский | Сон - это для слабаков |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | النوم للجبناء |
| `danish` | Danca | Dansk | Kun slapsvanse sover |
| `norwegian` | Norveççe | Norsk | Søvn er for pingler |
| `swedish` | İsveççe | Svenska | Sova gör bara mesar |
| `indonesian` | Endonezce | Bahasa Indonesia | Tidur itu buat yang lemah |
| `japanese` | Japonca | 日本語 | 寝る間を惜しむ |
| `korean` | Korece | 한국어 | 이 정도 시간으로 잠이 옵니까? |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 懦夫才去睡觉 |

### Kademe 13 — `0x1003B5DD` (216 .. < 240 saat (9. gün) | `9g 00s 00d .. 9g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `777600 <= total_seconds < 864000 (days == 9)` (`777.600 .. 863.999 sn`)
- **Türkçe:** `FM dışında başka sorumlulukların da vardır herhalde. Okul gibi veya iş gibi... İkisi de yoksa oynamaya devam et, boş ver`
- **İngilizce:** `Remember to call your work and ask for more sick leave`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | FM dışında başka sorumlulukların da vardır herhalde. Okul gibi veya iş gibi... İkisi de yoksa oynamaya devam et, boş ver |
| `english` | İngilizce (UK) | English | Remember to call your work and ask for more sick leave |
| `english (us)` | İngilizce (ABD) | English (US) | Remember to call your work and ask for more sick leave |
| `german` | Almanca | Deutsch | Nicht vergessen: Auf der Arbeit anrufen und länger krankmelden! |
| `spanish` | İspanyolca | Español | Recuerda llamar al trabajo y pedir otra baja por enfermedad |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Recuerda llamar al trabajo y pedir otra baja por enfermedad |
| `french` | Fransızca | Français | N'oubliez pas d'appeler votre patron pour prolonger votre congé maladie |
| `italian` | İtalyanca | Italiano | Ricordati di chiamare il posto di lavoro e di chiedere qualche giorno di malattia in più |
| `portuguese` | Portekizce | Português | Lembre-se de ligar para o seu emprego para prolongar a sua baixa por doença |
| `dutch` | Felemenkçe | Nederlands | Vergeet niet je baas te bellen en je weer ziek te melden |
| `polish` | Lehçe | Polski | Nie zapomnij zadzwonić do pracy, żeby przedłużyć zwolnienie |
| `greek` | Yunanca | Ελληνικά | Απλά θυμήσου να πάρεις την δουλειά σου και να τους ζητήσεις και άλλη αναρρωτική άδεια |
| `russian` | Rusça | Русский | Не забудьте позвонить на работу и взять отпуск по болезни |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | تذكر أن تتواصل مع العمل وتطلب المزيد من الإجازات المرضية |
| `danish` | Danca | Dansk | Husk at ringe til din arbejdsplads og sygemelde dig igen |
| `norwegian` | Norveççe | Norsk | Husk å ringe jobben og be om forlengelse av sykefraværet |
| `swedish` | İsveççe | Svenska | Kom ihåg att ringa jobbet och begära ytterligare sjukledighet |
| `indonesian` | Endonezce | Bahasa Indonesia | Ingat untuk menelepon tempat kerjamu dan minta tambahan cuti sakit |
| `japanese` | Japonca | 日本語 | 職場に明日も病欠すると伝えるのをお忘れなく |
| `korean` | Korece | 한국어 | 회사에 연락해서 아파서 결근한다고 얘기하는 거 잊지 마세요 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 别忘了给老板打个电话，就说自己要休产假 |

### Kademe 14 — `0x1003B5DC` (240 .. < 264 saat (10. gün) | `10g 00s 00d .. 10g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `864000 <= total_seconds < 950400 (days == 10)` (`864.000 .. 950.399 sn`)
- **Türkçe:** `Arada sevdiklerini falan ara da merak etmesinler`
- **İngilizce:** `Remember to call your family and ask for more sick leave`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Arada sevdiklerini falan ara da merak etmesinler |
| `english` | İngilizce (UK) | English | Remember to call your family and ask for more sick leave |
| `english (us)` | İngilizce (ABD) | English (US) | Remember to call your family and ask for more sick leave |
| `german` | Almanca | Deutsch | Nicht vergessen: Familie anrufen und länger krankmelden! |
| `spanish` | İspanyolca | Español | Recuerda llamar a la familia y pedir otro permiso por enfermedad |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Recuerda llamar a la familia y pedir otro permiso por enfermedad |
| `french` | Fransızca | Français | N'oubliez pas d'appeler votre famille pour leur dire que vous êtes malade |
| `italian` | İtalyanca | Italiano | Ricordati di chiamare la tua famiglia e di chiedere qualche giorno di malattia in più |
| `portuguese` | Portekizce | Português | Lembre-se de ligar à sua família e prolongar a sua baixa por doença |
| `dutch` | Felemenkçe | Nederlands | Vergeet niet je familie te bellen en je alweer ziek te melden |
| `polish` | Lehçe | Polski | Pamiętaj, żeby zadzwonić do rodziny, niech ci załatwią dłuższe chorobowe |
| `greek` | Yunanca | Ελληνικά | Απλά θυμήσου να πάρεις τους δικούς σου και να ζητήσεις και άλλη αναρρωτική άδεια |
| `russian` | Rusça | Русский | Не забудьте сообщить своей семье, что берете отпуск по болезни |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | تذكر أن تتصل بعائلتك وتطلب المزيد من الإجازات المرضية |
| `danish` | Danca | Dansk | Husk at ringe til din familie og sygemelde dig igen |
| `norwegian` | Norveççe | Norsk | Husk å ringe familien og be om forlengelse av sykefraværet |
| `swedish` | İsveççe | Svenska | Kom ihåg att ringa familjen och meddela att du fortfarande är sjuk |
| `indonesian` | Endonezce | Bahasa Indonesia | Ingat untuk menelepon keluargamu dan minta tambahan cuti sakit |
| `japanese` | Japonca | 日本語 | 家族に明日も病欠すると伝えるのをお忘れなく |
| `korean` | Korece | 한국어 | 가족들에게 얘기해서 아파서 못 가겠다고 얘기하는 거 잊지 마세요 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 别忘了给父母打个电话，就说自己在火星出差 |

### Kademe 15 — `0x1003B5DB` (264 .. < 312 saat (11-12. gün) | `11g 00s 00d .. 12g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `950400 <= total_seconds < 1123200 (11 <= days < 13)` (`950.400 .. 1.123.199 sn`)
- **Türkçe:** `Artık bir Football Manager uzmanı sayılırsın`
- **İngilizce:** `I am now a Football Manager expert`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Artık bir Football Manager uzmanı sayılırsın |
| `english` | İngilizce (UK) | English | I am now a Football Manager expert |
| `english (us)` | İngilizce (ABD) | English (US) | I am now a Football Manager expert |
| `german` | Almanca | Deutsch | Jetzt bin ich ein „Football Manager“-Experte! |
| `spanish` | İspanyolca | Español | Ya soy un experto en el Football Manager |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Ya soy un experto en el Football Manager |
| `french` | Fransızca | Français | C'est officiel: je suis un spécialiste de Football Manager |
| `italian` | İtalyanca | Italiano | Adesso sono un esperto di Football Manager |
| `portuguese` | Portekizce | Português | Agora já sou especialista no Football Manager |
| `dutch` | Felemenkçe | Nederlands | Ik ben nu officieel een Football Manager-expert |
| `polish` | Lehçe | Polski | Jestem teraz ekspertem od gry Football Manager!!!1111jedenjedenjeden |
| `greek` | Yunanca | Ελληνικά | Είμαι αυθεντία στο Football Manager |
| `russian` | Rusça | Русский | Я теперь эксперт в Football Manager |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | أصبحت خبيرًا في لعبة Football Manager |
| `danish` | Danca | Dansk | Jeg er nu specialist i Football Manager |
| `norwegian` | Norveççe | Norsk | Jeg er nå en Football Manager-ekspert |
| `swedish` | İsveççe | Svenska | Jag är numer expert på Football Manager |
| `indonesian` | Endonezce | Bahasa Indonesia | Aku sekarang ahli Football Manager |
| `japanese` | Japonca | 日本語 | 今やFootball Managerの達人だ |
| `korean` | Korece | 한국어 | 나는 이제 풋볼 매니저 전문가가 됐다 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 活活，现在本人不愧为全球首席《足球经理》专家! |

### Kademe 16 — `0x1003B5DA` (312 .. < 360 saat (13-14. gün) | `13g 00s 00d .. 14g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `1123200 <= total_seconds < 1296000 (13 <= days < 15)` (`1.123.200 .. 1.295.999 sn`)
- **Türkçe:** `Football Manager oynadığını öz geçmişine ekleyebilirsin artık`
- **İngilizce:** `I think I should include Football Manager on my CV`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Football Manager oynadığını öz geçmişine ekleyebilirsin artık |
| `english` | İngilizce (UK) | English | I think I should include Football Manager on my CV |
| `english (us)` | İngilizce (ABD) | English (US) | I think I should include Football Manager on my resume |
| `german` | Almanca | Deutsch | Kann man den Football Manager im Lebenslauf erwähnen? |
| `spanish` | İspanyolca | Español | Creo que debería incluir el Football Manager en mi currículum |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Creo que debería incluir el Football Manager en mi currículum |
| `french` | Fransızca | Français | Je crois que je vais inclure Football Manager dans mon Curriculum Vitae |
| `italian` | İtalyanca | Italiano | Penso che dovrei aggiungere Football Manager al mio CV |
| `portuguese` | Portekizce | Português | Acho que devia incluir o Football Manager no meu currículo |
| `dutch` | Felemenkçe | Nederlands | Ik denk dat ik Football Manager maar op mijn CV ga zetten |
| `polish` | Lehçe | Polski | Sądzę, że powinienem umieścić grę Football Manager w moim CV |
| `greek` | Yunanca | Ελληνικά | Μάλλον πρέπει να προσθέσω το Football Manager στο βιογραφικό μου |
| `russian` | Rusça | Русский | Я думаю, что должен включить Football Manager в мое резюме |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | أعتقد أن بإمكاني وضع Football Manager في سيرتي الذاتية |
| `danish` | Danca | Dansk | Jeg tror, jeg kan tage Football Manager med på mit CV |
| `norwegian` | Norveççe | Norsk | Jeg tror jeg burde ta med Football Manager på CV-en min |
| `swedish` | İsveççe | Svenska | Jag tror att jag skall ta med Football Manager på mitt CV |
| `indonesian` | Endonezce | Bahasa Indonesia | Sepertinya aku harus mencantumkan Football Manager di CV-ku |
| `japanese` | Japonca | 日本語 | 履歴書に「Football Managerを経験」って書けそう |
| `korean` | Korece | 한국어 | 내 이력서에 풋볼 매니저 경력도 포함시켜야 한다고 생각한다 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 要是梦里也能玩《足球经理》就好了... |

### Kademe 17 — `0x1003B5D9` (360 .. < 408 saat (15-16. gün) | `15g 00s 00d .. 16g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `1296000 <= total_seconds < 1468800 (15 <= days < 17)` (`1.296.000 .. 1.468.799 sn`)
- **Türkçe:** `Şu oyuna gösterdiğin ilgiyi derslerine gösterseydin...`
- **İngilizce:** `No-one can accuse you of lacking commitment`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Şu oyuna gösterdiğin ilgiyi derslerine gösterseydin... |
| `english` | İngilizce (UK) | English | No-one can accuse you of lacking commitment |
| `english (us)` | İngilizce (ABD) | English (US) | Nobody can accuse you of lacking commitment |
| `german` | Almanca | Deutsch | Niemand kann Ihnen mangelndes Engagement vorwerfen! |
| `spanish` | İspanyolca | Español | Nadie podrá acusarte de falta de interés en esto |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Nadie podrá acusarte de falta de interés en esto |
| `french` | Fransızca | Français | On ne peut pas vous accuser de manquer de résolution |
| `italian` | İtalyanca | Italiano | Nessuno può dire che non ti impegni |
| `portuguese` | Portekizce | Português | Ninguém pode acusá-lo de falta de empenho |
| `dutch` | Felemenkçe | Nederlands | Niemand kan beweren dat je de kantjes ervanaf loopt |
| `polish` | Lehçe | Polski | Nikt nie może cię oskarżyć o brak zaangażowania |
| `greek` | Yunanca | Ελληνικά | Κανείς δεν μπορεί να σε κατηγορήσει για έλλειψη αφοσίωσης |
| `russian` | Rusça | Русский | Ну вот, уже никто никого не пилит... |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | لا يمكن لأي شخص اتهامك بقلة الالتزام |
| `danish` | Danca | Dansk | Ingen kan beskylde dig for manglende engagement |
| `norwegian` | Norveççe | Norsk | Ingen kan beskylde deg for å mangle engasjement |
| `swedish` | İsveççe | Svenska | Ingen kan anklaga dig för att inte vara hängiven |
| `indonesian` | Endonezce | Bahasa Indonesia | Tak ada yang bisa menuduh kamu kurang berkomitmen |
| `japanese` | Japonca | 日本語 | 人付き合いが苦手でも、だれも責めません |
| `korean` | Korece | 한국어 | 집 밖으로 나가지 않는다고 해서 누구도 내게 뭐라 할 자격은 없다 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 现在没有人会说你是个没有责任心的人了 |

### Kademe 18 — `0x1003B5D8` (408 .. < 456 saat (17-18. gün) | `17g 00s 00d .. 18g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `1468800 <= total_seconds < 1641600 (17 <= days < 19)` (`1.468.800 .. 1.641.599 sn`)
- **Türkçe:** `Biraz da kız arkadaşınla ilgilen. Varsa tabii...`
- **İngilizce:** `Your relationship has now expired`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Biraz da kız arkadaşınla ilgilen. Varsa tabii... |
| `english` | İngilizce (UK) | English | Your relationship has now expired |
| `english (us)` | İngilizce (ABD) | English (US) | Your relationship has now expired |
| `german` | Almanca | Deutsch | Ihre Beziehung ist gerade abgelaufen |
| `spanish` | İspanyolca | Español | Tus relaciones con el exterior han terminado |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Tus relaciones con el exterior han terminado |
| `french` | Fransızca | Français | Votre liaison amoureuse vient de toucher à sa fin |
| `italian` | İtalyanca | Italiano | La tua relazione è appena terminata |
| `portuguese` | Portekizce | Português | A sua relação expirou |
| `dutch` | Felemenkçe | Nederlands | Bij deze is je relatie afgelopen |
| `polish` | Lehçe | Polski | Twój towarzysz życiowy cię rzucił... |
| `greek` | Yunanca | Ελληνικά | Η σχέση σας έχει πλέον λήξει |
| `russian` | Rusça | Русский | Ваша семейная жизнь под угрозой! |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | انتهت صلاحية ارتباطك الآن |
| `danish` | Danca | Dansk | Dit forhold er nu udløbet |
| `norwegian` | Norveççe | Norsk | Forholdet ditt har nå gått ut på dato |
| `swedish` | İsveççe | Svenska | Ditt förhållande har nu gått ut... |
| `indonesian` | Endonezce | Bahasa Indonesia | Hubunganmu kini sudah berakhir |
| `japanese` | Japonca | 日本語 | そろそろ人間関係に影響が出てしまいます |
| `korean` | Korece | 한국어 | 이제 모든 대인관계가 파탄났습니다 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 你的朋友已经过期了，请下载新的版本... |

### Kademe 19 — `0x1003B5D7` (456 .. < 504 saat (19-20. gün) | `19g 00s 00d .. 20g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `1641600 <= total_seconds < 1814400 (19 <= days < 21)` (`1.641.600 .. 1.814.399 sn`)
- **Türkçe:** `Aslında bu oyunu ben istediğim an bırakırım. Hatta şu an bile bırakırım. Ama istemiyorum yani...`
- **İngilizce:** `I can give up this game whenever I like. I just don't want to yet...`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Aslında bu oyunu ben istediğim an bırakırım. Hatta şu an bile bırakırım. Ama istemiyorum yani... |
| `english` | İngilizce (UK) | English | I can give up this game whenever I like. I just don't want to yet... |
| `english (us)` | İngilizce (ABD) | English (US) | I can give up this game whenever I like. I just don't want to yet... |
| `german` | Almanca | Deutsch | Ich kann aufhören, wenn ich will, ich will nur nicht ... |
| `spanish` | İspanyolca | Español | Puedo dejar de jugar cuando quiera. Pero de momento no... |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Puedo dejar de jugar cuando quiera. Pero de momento no... |
| `french` | Fransızca | Français | J'arrête de jouer quand je veux. J'ai juste pas envie... |
| `italian` | İtalyanca | Italiano | Posso smettere di giocare quando voglio. Semplicemente non voglio ancora... |
| `portuguese` | Portekizce | Português | Consigo parar de jogar sempre que quiser. Só que ainda não quero... |
| `dutch` | Felemenkçe | Nederlands | Ik kan stoppen met spelen wanneer ik maar wil. Ik wil het alleen nog niet... |
| `polish` | Lehçe | Polski | Mogę przestać grać, gdy tylko zechcę. A na razie nie chcę przestać... |
| `greek` | Yunanca | Ελληνικά | Μπορώ να κλείσω το παιχνίδι όποτε θέλω. Απλά δεν θέλω ακόμη... |
| `russian` | Rusça | Русский | Я могу прервать игру когда захочу. Просто я еще не хочу... |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | يمكنني التوقف عن لعب هذه اللعبة حينما أريد، لكنني لا أريد ذلك بعد... |
| `danish` | Danca | Dansk | Jeg kan stoppe det her spil, når jeg vil. Jeg vil bare ikke endnu... |
| `norwegian` | Norveççe | Norsk | Jeg kan stoppe å spille dette spillet når jeg vil. Jeg vil bare ikke riktig enda... |
| `swedish` | İsveççe | Svenska | Jag kan sluta spela när som helst. Jag vill bara inte sluta ännu... |
| `indonesian` | Endonezce | Bahasa Indonesia | Aku bisa berhenti main kapan saja. Cuma belum mau aja... |
| `japanese` | Japonca | 日本語 | いつだってやめられるけど、まだそのときじゃない… |
| `korean` | Korece | 한국어 | 원한다면 언제든 그만둘 수 있다. 다만 아직 그만둘 생각이 없을 뿐... |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 我可以随时放弃这个游戏，只是现在还没这个打算... |

### Kademe 20 — `0x1003B5D6` (504 .. < 624 saat (21-25. gün) | `21g 00s 00d .. 25g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `1814400 <= total_seconds < 2246400 (21 <= days < 26)` (`1.814.400 .. 2.246.399 sn`)
- **Türkçe:** `Bu oyun bi' harika dostum`
- **İngilizce:** `This is my life and I'll do what I want with it`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Bu oyun bi' harika dostum |
| `english` | İngilizce (UK) | English | This is my life and I'll do what I want with it |
| `english (us)` | İngilizce (ABD) | English (US) | This is my life and I'll do what I want with it |
| `german` | Almanca | Deutsch | Das ist mein Leben und ich mache damit, was ich will |
| `spanish` | İspanyolca | Español | Esta es mi vida y haré con ella lo que me dé la gana |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Esta es mi vida y haré con ella lo que me dé la gana |
| `french` | Fransızca | Français | C'est ma vie et j'en fais ce que je veux. |
| `italian` | İtalyanca | Italiano | È la mia vita e ne faccio ciò che voglio |
| `portuguese` | Portekizce | Português | Esta é a minha vida e eu faço o que quiser com ela |
| `dutch` | Felemenkçe | Nederlands | Het is mijn leven en ik doe ermee wat ik wil |
| `polish` | Lehçe | Polski | To moje życie i mogę robić z nim, co zechcę |
| `greek` | Yunanca | Ελληνικά | Αυτή είναι η ζωή μου και θα κάνω ότι θέλω με αυτή |
| `russian` | Rusça | Русский | Это моя жизнь и я буду делать с ней все, что захочу |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | هذه حياتي وسأفعل ما أريده |
| `danish` | Danca | Dansk | Det er mit liv, og jeg bestemmer, hvordan jeg bruger det |
| `norwegian` | Norveççe | Norsk | Det er mitt liv, og jeg gjør hva jeg vil med det |
| `swedish` | İsveççe | Svenska | Det här är mitt liv och jag gör vad jag vill med det! |
| `indonesian` | Endonezce | Bahasa Indonesia | Ini hidupku dan aku akan melakukan apa pun yang kuinginkan |
| `japanese` | Japonca | 日本語 | 自分の人生なんだから好きに生きたっていいじゃないか |
| `korean` | Korece | 한국어 | 이제 FM은 내 생활의 일부가 되었으며 내가 원하는 한 계속 함께 할 것이다 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 这就是我的生活，我选择我喜欢 |

### Kademe 21 — `0x1003B5D5` (624 .. < 744 saat (26-30. gün) | `26g 00s 00d .. 30g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `2246400 <= total_seconds < 2678400 (26 <= days < 31)` (`2.246.400 .. 2.678.399 sn`)
- **Türkçe:** `Biraz dik otur, kamburun çıkmasın`
- **İngilizce:** `Repetitive Strain Injury anyone?`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Biraz dik otur, kamburun çıkmasın |
| `english` | İngilizce (UK) | English | Repetitive Strain Injury anyone? |
| `english (us)` | İngilizce (ABD) | English (US) | Repetitive Strain Injury anyone? |
| `german` | Almanca | Deutsch | Irgendjemand überlastet? |
| `spanish` | İspanyolca | Español | ¿Alguien tiene una lesión crónica en los nervios? |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | ¿Alguien tiene una lesión crónica en los nervios? |
| `french` | Fransızca | Français | Troubles musculo-squelettiques? Connais pas. |
| `italian` | İtalyanca | Italiano | Crampi alle dita? |
| `portuguese` | Portekizce | Português | Alguém quer uma Lesão por Esforços Repetitivos? |
| `dutch` | Felemenkçe | Nederlands | Wie wil er RSI? |
| `polish` | Lehçe | Polski | Jak tam nadgarstek? Nie boli aby? |
| `greek` | Yunanca | Ελληνικά | Συνεχόμενες Θλάσεις κανείς; |
| `russian` | Rusça | Русский | Повторное растяжение, кто-нибудь сделает массаж? |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | هل يعاني أي شخص آلام لإجهاد المتكرر؟ |
| `danish` | Danca | Dansk | Nogen med skader på grund af ensidigt, gentaget arbejde? |
| `norwegian` | Norveççe | Norsk | Har du hørt om 'musearm'? |
| `swedish` | İsveççe | Svenska | Någon som har dragit på sig förslitningsskador efter repetitiv rörelse? |
| `indonesian` | Endonezce | Bahasa Indonesia | Ada yang kena cedera akibat gerakan berulang? |
| `japanese` | Japonca | 日本語 | 腱鞘炎になっていませんか？ |
| `korean` | Korece | 한국어 | 손과 팔이 저리지 않나요? 바로 '반복사용 긴장성 손상 증후군(RSI)'입니다 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 屁股还没坐疼? |

### Kademe 22 — `0x1003B5D4` (744 .. < 864 saat (31-35. gün) | `31g 00s 00d .. 35g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `2678400 <= total_seconds < 3110400 (31 <= days < 36)` (`2.678.400 .. 3.110.399 sn`)
- **Türkçe:** `Aslında oyun bağımlılık falan yaratmadı. Ben oynamayı bırakamıyorum sadece. Hepsi bu...`
- **İngilizce:** `It's not really addictive. I just can't stop playing...`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Aslında oyun bağımlılık falan yaratmadı. Ben oynamayı bırakamıyorum sadece. Hepsi bu... |
| `english` | İngilizce (UK) | English | It's not really addictive. I just can't stop playing... |
| `english (us)` | İngilizce (ABD) | English (US) | It's not really addictive. I just can't stop playing... |
| `german` | Almanca | Deutsch | Nein, ich bin nicht süchtig. Ich kann halt nur nicht aufhören zu spielen ... |
| `spanish` | İspanyolca | Español | La verdad es que no es tan adictivo. Lo que pasa es que no puedo dejar de jugar... |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | La verdad es que no es tan adictivo. Lo que pasa es que no puedo dejar de jugar... |
| `french` | Fransızca | Français | Je ne suis pas vraiment accro, c'est juste que je ne peux pas arrêter de jouer... |
| `italian` | İtalyanca | Italiano | Non provoca assuefazione. Solo non riesco a smettere di giocare... |
| `portuguese` | Portekizce | Português | Não é que seja viciante. Só que não consigo deixar de jogar... |
| `dutch` | Felemenkçe | Nederlands | Het is niet echt verslavend. Ik kan alleen niet stoppen met spelen... |
| `polish` | Lehçe | Polski | Ta gra wcale nie uzależnia. Ja po prostu nie mogę przestać grać... |
| `greek` | Yunanca | Ελληνικά | Εντάξει, δεν είναι εθιστικό. Απλά εγώ δεν μπορώ να σταματήσω να παίζω... |
| `russian` | Rusça | Русский | Это не зависимость, просто я не могу остановиться... |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | لست مدمنًا للعبة، لكنني لا أستطيع التوقف عن اللعب وحسب... |
| `danish` | Danca | Dansk | Det er egentlig ikke vanedannende. Jeg kan bare ikke holde op med at spille... |
| `norwegian` | Norveççe | Norsk | Jeg er egentlig ikke avhengig. Jeg bare kan ikke slutte å spille... |
| `swedish` | İsveççe | Svenska | Det är faktiskt inte beroendeframkallande. Det är bara så att jag inte kan sluta spela... |
| `indonesian` | Endonezce | Bahasa Indonesia | Ini sebenarnya tidak membuat kecanduan. Aku cuma tidak bisa berhenti main... |
| `japanese` | Japonca | 日本語 | 中毒なんかじゃない。やめられないだけさ… |
| `korean` | Korece | 한국어 | 사실 중독된 것은 아니다. 다만 멈출 수 없을 뿐... |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 我还没上瘾那。 我只是停不下来而已... |

### Kademe 23 — `0x1003B5D3` (864 .. < 984 saat (36-40. gün) | `36g 00s 00d .. 40g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `3110400 <= total_seconds < 3542400 (36 <= days < 41)` (`3.110.400 .. 3.542.399 sn`)
- **Türkçe:** `Arada insan içine çıkmayı dene. İnsan içine çıkmak derken feysbuk, tivitır falan değil. Kanlı, canlı insanlarla konuşmayı dene`
- **İngilizce:** `It's been a while since I've had any human contact`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Arada insan içine çıkmayı dene. İnsan içine çıkmak derken feysbuk, tivitır falan değil. Kanlı, canlı insanlarla konuşmayı dene |
| `english` | İngilizce (UK) | English | It's been a while since I've had any human contact |
| `english (us)` | İngilizce (ABD) | English (US) | It's been a while since I've had any human contact |
| `german` | Almanca | Deutsch | Der letzte Kontakt zu einem menschlichen Wesen liegt bereits ein wenig zurück ... |
| `spanish` | İspanyolca | Español | Ya ha pasado un rato desde que tuve mi último contacto con los humanos |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Ya pasó un tiempo desde que tuve mi último contacto con los humanos |
| `french` | Fransızca | Français | Cela fait un bout de temps que je n'ai pas rencontré d'êtres humains |
| `italian` | İtalyanca | Italiano | È da un po' di tempo che non ho alcun contatto con il mondo esterno |
| `portuguese` | Portekizce | Português | Há já algum tempo que não tenho contacto com seres humanos |
| `dutch` | Felemenkçe | Nederlands | Het is alweer een tijdje geleden dat ik een vorm van menselijk contact heb gehad |
| `polish` | Lehçe | Polski | Już dawno nie miałem kontaktu z człowiekiem |
| `greek` | Yunanca | Ελληνικά | Πάει καιρός από τότε που συνάντησα άνθρωπο |
| `russian` | Rusça | Русский | Это было во времена, когда я общался с людьми |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | لقد مضى وقت منذ أن تعاملت مع شخص ما |
| `danish` | Danca | Dansk | Det er et stykke tid siden, jeg har haft kontakt med mennesker |
| `norwegian` | Norveççe | Norsk | Er en stund siden jeg hadde kontakt med andre mennesker |
| `swedish` | İsveççe | Svenska | Det är ett tag sedan jag träffade en människa |
| `indonesian` | Endonezce | Bahasa Indonesia | Sudah lama aku tidak punya kontak dengan manusia |
| `japanese` | Japonca | 日本語 | 最後に生身の人間と話してからずいぶん経ったような… |
| `korean` | Korece | 한국어 | 인간과 접촉해본지 오래되었군요 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 已经很长时间没和人说过话了我... |

### Kademe 24 — `0x1003B5D2` (984 .. < 1.104 saat (41-45. gün) | `41g 00s 00d .. 45g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `3542400 <= total_seconds < 3974400 (41 <= days < 46)` (`3.542.400 .. 3.974.399 sn`)
- **Türkçe:** `İnsan olduğunu hatırla. Arada gez, toz`
- **İngilizce:** `What are humans?`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | İnsan olduğunu hatırla. Arada gez, toz |
| `english` | İngilizce (UK) | English | What are humans? |
| `english (us)` | İngilizce (ABD) | English (US) | What are humans? |
| `german` | Almanca | Deutsch | Was sind Menschen?? |
| `spanish` | İspanyolca | Español | ¿Qué son los humanos? |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | ¿Qué es un humano? |
| `french` | Fransızca | Français | Un être humain? Qu'est-ce que c'est ? |
| `italian` | İtalyanca | Italiano | Cos'è l'umanità? |
| `portuguese` | Portekizce | Português | O que são humanos? |
| `dutch` | Felemenkçe | Nederlands | Mensen - wat zijn dat? |
| `polish` | Lehçe | Polski | Ludzie? Co to takiego? |
| `greek` | Yunanca | Ελληνικά | Τι είναι ο άνθρωπος; |
| `russian` | Rusça | Русский | Что такое 'люди'? |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | مَن هم البشر؟ |
| `danish` | Danca | Dansk | Hvad er mennesker? |
| `norwegian` | Norveççe | Norsk | Mennesker? Hva er det? |
| `swedish` | İsveççe | Svenska | Människor? Vad är det för något? |
| `indonesian` | Endonezce | Bahasa Indonesia | Apa itu manusia? |
| `japanese` | Japonca | 日本語 | 人間とは何か…覚えていますか？ |
| `korean` | Korece | 한국어 | 인간의 한계를 넘어섰음 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 神仙? 妖怪? 谢谢! |

### Kademe 25 — `0x1003B5D1` (1.104 .. < 1.224 saat (46-50. gün) | `46g 00s 00d .. 50g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `3974400 <= total_seconds < 4406400 (46 <= days < 51)` (`3.974.400 .. 4.406.399 sn`)
- **Türkçe:** `Sırf bu bölümde ne yazacak diye oyunu tatil moduna getirerek oynadın, değil mi?`
- **İngilizce:** `You just put the game on holiday to see these messages, didn't you?`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Sırf bu bölümde ne yazacak diye oyunu tatil moduna getirerek oynadın, değil mi? |
| `english` | İngilizce (UK) | English | You just put the game on holiday to see these messages, didn't you? |
| `english (us)` | İngilizce (ABD) | English (US) | You just put the game on vacation to see these messages, didn't you? |
| `german` | Almanca | Deutsch | Sie sind einfach in Urlaub gegangen, um all diese Meldungen zu sehen, stimmt’s? |
| `spanish` | İspanyolca | Español | Acabas de irte de vacaciones solo para ver estos mensajes, ¿verdad? |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Acabas de irte de vacaciones solo para ver estos mensajes, ¿verdad? |
| `french` | Fransızca | Français | N'est-ce pas pour voir ces messages que vous êtes partis en vacances ?... |
| `italian` | İtalyanca | Italiano | Ti sei messo in vacanza solo per leggere questi messaggi, giusto? |
| `portuguese` | Portekizce | Português | Deu umas férias ao jogo para ver estas mensagens, não? |
| `dutch` | Felemenkçe | Nederlands | Je hebt het spel gewoon op de vakantiemodus gezet puur om deze berichten te kunnen zien, of niet soms? |
| `polish` | Lehçe | Polski | Odpaliłeś grę w trybie wakacyjnym, żeby zobaczyć te komunikaty, prawda? |
| `greek` | Yunanca | Ελληνικά | Έλα πες την αλήθεια, έβαλες το παιχνίδι "σε διακοπές" μόνο και μόνο για να δεις αυτά τα μηνύματα; |
| `russian` | Rusça | Русский | Вы засели за игру в праздник, чтобы увидеть это сообщение, не правда ли? |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | هل تقرر موعد المباراة ليكون في إجازة لرؤية مثل هذه الرسائل، أليس كذلك؟ |
| `danish` | Danca | Dansk | Du sendte lige spillet på ferie for at få vist disse meddelelser, gjorde du ikke? |
| `norwegian` | Norveççe | Norsk | Du satte spillet på ferie bare for å se disse meldingene, ikke sant? |
| `swedish` | İsveççe | Svenska | Du gick på semester bara för att se dessa meddelanden, eller hur? |
| `indonesian` | Endonezce | Bahasa Indonesia | Kamu sengaja mengaktifkan mode liburan cuma untuk melihat pesan-pesan ini, kan? |
| `japanese` | Japonca | 日本語 | まさか、このメッセージが見たくてゲームを休暇中ステータスにしていた…とかじゃないでしょうね？ |
| `korean` | Korece | 한국어 | 당신 솔직히 중독 메시지를 보려고 게임을 계속 휴가 상태로 돌리는 것 아닌가요? |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 你一定是让自己放假，然后忘记关机，才看到这个信息的吧? |

### Kademe 26 — `0x1003B5D0` (1.224 .. < 2.424 saat (51-100. gün) | `51g 00s 00d .. 100g 23s 59d 59sn`)
- **Tetiklenme Şartı (C++):** `4406400 <= total_seconds < 8726400 (51 <= days < 101)` (`4.406.400 .. 8.726.399 sn`)
- **Türkçe:** `Ben aslında yoğum, yoğ. Sen sağdan devam et...`
- **İngilizce:** `Nothing to see here, move along...`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Ben aslında yoğum, yoğ. Sen sağdan devam et... |
| `english` | İngilizce (UK) | English | Nothing to see here, move along... |
| `english (us)` | İngilizce (ABD) | English (US) | Nothing to see here, move along... |
| `german` | Almanca | Deutsch | Hier gibt’s nichts zu sehen, weitermachen! |
| `spanish` | İspanyolca | Español | Nada que ver aquí, continúa... |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Nada que ver aquí, continúen... |
| `french` | Fransızca | Français | Circulez, y a rien à voir... |
| `italian` | İtalyanca | Italiano | Non c'è niente da guardare, vai via... |
| `portuguese` | Portekizce | Português | Aqui não há nada para ver, siga em frente... |
| `dutch` | Felemenkçe | Nederlands | Er is hier niks te zien, doorlopen maar... |
| `polish` | Lehçe | Polski | Nic tu nie ma, sio stąd... |
| `greek` | Yunanca | Ελληνικά | Δεν έχουμε να πούμε τίποτα, προχώρα... |
| `russian` | Rusça | Русский | Нечего тут заглядывать, проходите, проходите... |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | لا يوجد شيء لعرضه هنا، تابع التقدم... |
| `danish` | Danca | Dansk | Intet at se her, fortsæt... |
| `norwegian` | Norveççe | Norsk | Ingenting å se på her, bare gå videre... |
| `swedish` | İsveççe | Svenska | Här finns inget att se. Gå vidare bara... |
| `indonesian` | Endonezce | Bahasa Indonesia | Tidak ada apa-apa di sini, lanjut jalan... |
| `japanese` | Japonca | 日本語 | まだまだこれからです… |
| `korean` | Korece | 한국어 | 볼 거 없다. 어서 게임으로... |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 这里已经没什么新玩意儿了，转移目标吧同学... |

### Kademe 27 — `0x1003B5CF` (>= 2.424 saat (101+ gün) | `>= 101g 00s 00d 00sn`)
- **Tetiklenme Şartı (C++):** `total_seconds >= 8726400 (days >= 101)` (`>= 8.726.400 sn`)
- **Türkçe:** `Sports Interactive'teki herkes seni tebrik ediyor. Bu kadar yapabileceğini hiç düşünmemiştik`
- **İngilizce:** `Congratulations from everyone at Sports Interactive. We never thought you'd make it this far`

| Dil Kodu (`.ltc`) | Dil (TR) | Yerel Adı | Oyun İçi Metin |
| :--- | :--- | :--- | :--- |
| `turkish` | Türkçe | Türkçe | Sports Interactive'teki herkes seni tebrik ediyor. Bu kadar yapabileceğini hiç düşünmemiştik |
| `english` | İngilizce (UK) | English | Congratulations from everyone at Sports Interactive. We never thought you'd make it this far |
| `english (us)` | İngilizce (ABD) | English (US) | Congratulations from everyone at Sports Interactive. We never thought you'd make it this far |
| `german` | Almanca | Deutsch | Glückwunsch von Sports Interactive! Wir haben nicht gedacht, dass Sie so weit kommen ... |
| `spanish` | İspanyolca | Español | Felicidades a todo el mundo de Sports Interactive. Nunca creímos que llegarías tan lejos |
| `spanish (latam)` | İspanyolca (LatAm) | Español latinoamericano | Felicidades a todo el mundo de Sports Interactive. Nunca creímos que llegarías tan lejos. |
| `french` | Fransızca | Français | Félicitations de la part de tous à Sports Interactive. Nous n'aurions jamais imaginé que vous iriez si loin. |
| `italian` | İtalyanca | Italiano | Congratulazioni da tutta la Sports Interactive. Non avremmo mai pensato che saresti potuto arrivare così lontano |
| `portuguese` | Portekizce | Português | Parabéns de todo o pessoal da Sports Interactive. Nunca pensámos que conseguisses chegar tão longe |
| `dutch` | Felemenkçe | Nederlands | Van harte gefeliciteerd namens iedereen bij Sports Interactive. We hadden nooit gedacht dat je zo ver zou komen |
| `polish` | Lehçe | Polski | Gratulacje od całej ekipy Sports Interactive. Nie sądziliśmy, że wytrzymasz tak długo |
| `greek` | Yunanca | Ελληνικά | Συγχαρητήρια από όλους μας στην Sports Interactive. Δεν περιμέναμε ποτέ ότι θα έφτανες τόσο μακριά |
| `russian` | Rusça | Русский | Примите поздравления от Sports Interactive. Мы даже предположить не могли, что вы так далеко зайдете. |
| `arabic` | Arapça | اَلْعَرَبِيَّةُ | تهانينا من الجميع في Sports Interactive. لم نعتقد إطلاقًا أنكم ستصلون إلى هذا الحد |
| `danish` | Danca | Dansk | Tillykke fra alle hos Sports Interactive. Vi havde ikke regnet med, at du ville komme så langt |
| `norwegian` | Norveççe | Norsk | Gratulerer fra alle i Sports Interactive. Vi hadde aldri trodd du ville nå så langt |
| `swedish` | İsveççe | Svenska | Grattis från oss alla på Sports Interactive. Vi trodde aldrig att du skulle nå så här långt. |
| `indonesian` | Endonezce | Bahasa Indonesia | Selamat dari semua orang di Sports Interactive. Kami tak pernah menyangka kamu bisa sejauh ini |
| `japanese` | Japonca | 日本語 | 予想を超える活躍にSports Interactive一同、心からのお祝いをお送りします |
| `korean` | Korece | 한국어 | 제작진 모두의 이름으로 축하드립니다. 솔직히 이 정도까지 중독되리라고는 생각하지 못했습니다 |
| `chinese` | Çince (Basitleştirilmiş) | 简体中文 | 请接受来自SI全体人员的敬意。 实在没想到会有人对我们的游戏执着那么久。 |
