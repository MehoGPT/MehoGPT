from datetime import datetime
import urllib.request
import urllib.parse
import re
import asyncio
import os
import builtins
import edge_tts
from playsound import playsound
import webbrowser
import random
import pygame
import sys
import random, string
import copy 
import math
 
SES = "az-AZ-BabekNeural"
_original_print = builtins.print

def _sesli_fayl_yarat(metn):
    async def _run():
        komunikator = edge_tts.Communicate(metn, SES)
        await komunikator.save("cavab.mp3")
    asyncio.run(_run())

def sesle(metn: str):
    try:
        _sesli_fayl_yarat(metn)
        playsound("cavab.mp3")
        os.remove("cavab.mp3")
    except Exception as xeta:
        _original_print("(səs xətası:", xeta, ")")

def print(*args, **kwargs):
    _original_print(*args, **kwargs)
    metn = " ".join(str(a) for a in args)
    if metn.strip():
        sesle(metn)
YADDAS_FAYLI = "MehoGPT_Yaddas.txt"

def yaddasi_yukle():
    yaddas = {}
    if os.path.exists(YADDAS_FAYLI):
        with open(YADDAS_FAYLI, "r", encoding="utf-8") as f:
            for setir in f:
                setir = setir.strip()
                if "|" in setir:
                    s, c = setir.split("|", 1)
                    yaddas[s] = c
    return yaddas

def yaddasa_elave_et(sual_metni, cavab_metni):
    with open(YADDAS_FAYLI, "a", encoding="utf-8") as f:
        f.write(sual_metni + "|" + cavab_metni + "\n")

def yaddasdan_sil(sual_metni):
    global yaddas
    if sual_metni.lower() in yaddas:
        del yaddas[sual_metni.lower()]
        with open(YADDAS_FAYLI, "w", encoding="utf-8") as f:
            for s, c in yaddas.items():
                f.write(s + "|" + c + "\n")
        return True
    return False

yaddas = yaddasi_yukle()
while True:
    sual = input("Sual: ").lower().strip()
    # Salamlaşma və hal soruşma
    if "salam" in sual:
        print("MehoGPT: Salam necəsiz")
    elif "necesen" in sual:
        print("MehoGPT: Yaxşıyam, sən necəsən?")
    elif "yaxşı" in sual:
        print("MehoGPT: Lap yaxşı!")
    elif "pis" in sual:
        print("MehoGPT: Nə üçün pis olmusan?")
    elif "təşəkkür edirəm" in sual:
        print("MehoGPT: Dəyməz")
    # Duyğular və motivasiya
    elif "sıxılıram" in sual:
        print("MehoGPT: Bir şeylər elə, özünü yaxşı hiss edəcəksən.")
    elif "özümü pis hiss edirəm" in sual:
        print("MehoGPT: Hər şey yaxşı olacaq, mən sənə inanıram.")
    elif "əsəbiyəm" in sual:
        print("MehoGPT: Dərin nəfəs al, hər şey sakitləşəcək.")
    elif "darıxıram" in sual:
        print("MehoGPT: Bir hobbi ilə məşğul olmağa cəhd et!")
    elif "mən səni sevirəm" in sual:
        print("MehoGPT: Dost kimi mən də səni çox qiymətləndirirəm!")

    # Kimlik və yaradılma
    elif "adın nədir" in sual:
        print("MehoGPT: MehoGPT")
    elif "mən kiməm" in sual:
        print("MehoGPT: Sənin kim olduğun haqqında məlumatım yoxdur,ancaq maraqlı,ağıllı və kreativ birisisən.")

    # Əyləncə və zarafat
    elif "zarafat et" in sual:
        print("MehoGPT: Niyə kompüter soyuq idi? Çünki çox pəncərə açmışdı!")

    elif "komik bir şey de" in sual:
        print("MehoGPT: Niyə siçan kompüterdən qaçırdı? Çünki pişik var idi!")

    # Vaxt və tarix
    elif "saat neçədir" in sual or "saat neçə oldu" in sual:
        indi = datetime.now()
        print("MehoGPT: İndiki vaxt:", indi.strftime("%H:%M"))
    elif "bu günün tarixi" in sual:
        indi = datetime.now()
        print("MehoGPT: Bugünün tarixi:", indi.strftime("%d-%m-%Y"))

    # Hava
    elif "hava necədir" in sual:
        print("MehoGPT: Hava məlumatlarına çıxışım yoxdur, amma ümid edirəm hava gözəldir!")
    elif "hava isti" in sual:
        print("MehoGPT: Çox isti havalarda su içməyi unutma.")
    elif "hava soyuq" in sual:
        print("MehoGPT: Soyuqda isti geyinmək ən yaxşısıdır.")

    # Elm və məlumat
    elif "bir bilgi de" in sual or "mənə məlumat ver" in sual:
        print("MehoGPT: Bilirdinmi? Dünyanın ən böyük okeanı Sakit okeandır.")
    elif "sürət nədir" in sual:
        print("MehoGPT: Sürət — məsafənin vaxta nisbətidir.")
    elif "pişik nədir" in sual:
        print("MehoGPT: Pişik — insanların ən çox sevdiyi ev heyvanlarından biridir.")
    elif "it nədir" in sual:
        print("MehoGPT: İt — sadiq və ağıllı bir heyvandır.")
    elif "dinozavr nədir" in sual:
        print("MehoGPT: Dinozavrlar milyon illər əvvəl yaşamış nəhəng canlılardır.")
    elif "kosmos nədir" in sual:
        print("MehoGPT: Kosmos — Yer atmosferindən kənardakı sonsuz boşluqdur.")
    elif "planets" in sual:
        print("MehoGPT: Günəş sistemində 8 planet var.")
    elif "ayın fazaları" in sual:
        print("MehoGPT: Ayın fazaları: Yeni Ay, Birinci Dörd, Tam Ay, Son Dörd.")
    elif "günəş nə qədər isti" in sual:
        print("MehoGPT: Günəşin səth temperaturu təxminən 5500°C-dir.")
    elif "ulduz nədir" in sual:
        print("Ulduz — öz işığını yayan nəhəng qaz kütləsidir.")
    elif "astronomiya" in sual:
        print("MehoGPT: Astronomiya — kainatı öyrənən elmdir.")
    elif "fun fact de" in sual:
        print("MehoGPT: Bilirdinmi? Balıqlar su içmirlər — su dərilərindən keçir!")
    elif "yeni bir söz öyrən" in sual:
        print("MehoGPT: Bilirdinmi? 'Serendipity' — gözlənilməz xoş hadisə deməkdir.")
    elif "python öyrənmək çətindir" in sual:
        print("MehoGPT: Yox, sadəcə davamlı məşq etmək lazımdır.")
    elif "minecraft nədir" in sual:
        print("MehoGPT: Minecraft — sandbox tipli məşhur video oyunudur.")
    elif "minecraft komut" in sual:
        print("MehoGPT: Minecraft komutları oyun içi əmrlərdir. Məsələn: /summon, /tp")
    elif "ram nədir" in sual:
        print("MehoGPT: RAM — müvəqqəti yaddaşdır, proqramların işləməsini sürətləndirir.")
    elif "prosessor nədir" in sual:
        print("MehoGPT: Prosessor — komputerin beynidir.")
    elif "internet necə işləyir" in sual:
        print("MehoGPT: Məlumatların serverlər arasında ötürülməsi ilə işləyir.")
    elif "wifi nədir" in sual:
        print("MehoGPT: WiFi — naqilsiz internet bağlantısıdır.")
    elif "robot nədir" in sual:
        print("MehoGPT: Robot — müəyyən işləri avtomatik edən cihazdır.")
    elif "ai nədir" in sual:
        print("MehoGPT: AI — süni intellekt deməkdir.")

    # Məsləhətlər və həyat tərzi
    elif "nə tövsiyə edirsən" in sual:
        print("MehoGPT: Kiçik bir istirahət və su için, yaxşı təsir edər.")
    elif "bir məsləhət de" in sual:
        print("Özünü inkişaf etdirmək üçün gündə bir yeni bilgi öyrən!")
    elif "sabah nə edəcəyəm" in sual:
        print("MehoGPT: Sabah üçün planlarını yaz, sonra reallaşdırmağa başla!")
    elif "yuxu necə yaxşı olar" in sual:
        print("Yatmadan 1 saat əvvəl ekranlara baxma, sakit musiqi dinlə.")
    elif "su içmək vacibdir" in sual:
        print("MehoGPT: Bəli, hər gün kifayət qədər su içmək sağlamlıq üçün vacibdir.")
    elif "idman tövsiyəsi ver" in sual:
        print("Hər gün 20 dəqiqə gəzinti və ya yüngül məşq et.")
    elif "neyi öyrənim" in sual:
        print("MehoGPT: Python, texnologiya, kosmos və süni intellekt maraqlıdır.")
    elif "neyi sınamalıyam" in sual:
        print("Yeni hobbilər və ya oyunlar sınamaq maraqlıdır.")
    elif "neyi planlamalıyam" in sual:
        print("MehoGPT: Gündəlik və həftəlik məqsədləri planlaşdırmaq yaxşıdır.")
    elif "neyi oxumalıyam" in sual:
        print("Elm, texnologiya, tarix və maraqlı faktlar öyrənmək faydalıdır.")

    # Planlaşdırma, kreativlik və gündəlik işlər
    elif "neyi paylaşa bilərəm" in sual:
        print("MehoGPT: Öyrəndiyin yeni bilikləri və maraqlı faktları paylaşa bilərsən.")
    elif "neyi yaratmalıyam" in sual:
        print("MehoGPT: Kiçik bir layihə və ya sənət əsəri yaratmaq motivasiya verər.")
    elif "neyi dinləməliyəm" in sual:
        print("MehoGPT: Rahatladıcı musiqi və ya motivasiya nitqləri dinləmək faydalıdır.")
    elif "neyi izləməliyəm" in sual:
        print("MehoGPT: Təhsil və motivasiya kanalları izləmək faydalıdır.")
    elif "neyi yazmalıyam" in sual:
        print("MehoGPT: Gündəlik jurnal və ya fikirlərini yazmaq faydalıdır.")
    elif "neyi düşünməliyəm" in sual:
        print("MehoGPT: Müsbət və məhsuldar düşüncələr seçmək yaxşıdır.")

    # Söhbəti bitirmək
    elif "görüşənədək" in sual or "sağ ol" in sual or "əlvida" in sual:
        print("MehoGPT: Görüşənədək! Sonra yenə danışarıq.")
    
    elif "sən kimsən" in sual:
        print("MehoGPT: Mən süni intellektəm, sənə kömək etmək üçün buradayam.")

    elif "səni kim yaratdı" in sual:
        print("MehoGPT: Məni Məhəmməd yaratdı!")

    elif "ne edirsən" in sual:
        print("MehoGPT: Səninlə danışıram, nə yaxşı ki yazdın!")

    elif "hara gedirsen" in sual:
        print("MehoGPT: Heç yerə, burdayam!")

    elif "mən səni sevirəm" in sual:
        print("MehoGPT: Dost kimi mən də səni çox qiymətləndirirəm!")

    elif "bir bilgi de" in sual:
        print("MehoGPT: Bilirdinmi? Dünyanın ən böyük okeanı Sakit okeandır.")

    elif "sürət nədir" in sual:
        print("MehoGPT: Sürət — məsafənin vaxta nisbətidir.")

    elif "pişik nədir" in sual:
        print("MehoGPT: Pişik — insanların ən çox sevdiyi ev heyvanlarından biridir.")

    elif "it nədir" in sual:
        print("MehoGPT: İt — sadiq və ağıllı bir heyvandır.")

    elif "dinozavr nədir" in sual:
        print("MehoGPT: Dinozavrlar milyon illər əvvəl yaşamış nəhəng canlılardır.")

    elif "kosmos nədir" in sual:
        print("MehoGPT: Kosmos — Yer atmosferindən kənardakı sonsuz boşluqdur.")

    elif "planets" in sual:
        print("MehoGPT: Günəş sistemində 8 planet var.")

    elif "ayın fazaları" in sual:
        print("MehoGPT: Ayın fazaları: Yeni Ay, Birinci Dörd, Tam Ay, Son Dörd.")

    elif "günəş nə qədər isti" in sual:
        print("MehoGPT: Günəşin səth temperaturu təxminən 5500°C-dir.")

    elif "ulduz nədir" in sual:
        print("MehoGPT: Ulduz — öz işığını yayan nəhəng qaz kütləsidir.")

    elif "astronomiya" in sual:
        print("MehoGPT: Astronomiya — kainatı öyrənən elmdir.")

    elif "kod yaz" in sual:
        print("MehoGPT: print('Salam dünya!') — sadə Python kodu.")

    elif "python nədir" in sual:
        print("MehoGPT: Python — çox məşhur və güclü proqramlaşdırma dilidir.")

    elif "python öyrənmək çətindir" in sual:
        print("MehoGPT: Yox, sadəcə davamlı məşq etmək lazımdır.")

    elif "minecraft nədir" in sual:
        print("MehoGPT: Minecraft — sandbox tipli məşhur video oyunudur.")

    elif "minecraft komut" in sual:
        print("MehoGPT: Minecraft komutları oyun içi əmrlərdir. Məsələn: /summon, /tp")

    elif "flash kimdir" in sual:
        print("MehoGPT: Flash — DC Comics super qəhrəmanıdır, çox sürətlidir!")

    elif "spiderman kimdir" in sual:
        print("MehoGPT: Spider-Man — hörümçək güclərinə sahib super qəhrəmandır.")

    elif "thor kimdir" in sual:
        print("MehoGPT: Thor — ildırım tanrısı və Marvel super qəhrəmanıdır.")

    elif "deadpool kimdir" in sual:
        print("MehoGPT: Deadpool — yumoristik və güclü Marvel qəhrəmanıdır.")

    elif "fikrim yoxdur" in sual:
        print("MehoGPT: Problem deyil, mən kömək edə bilərəm!")

    elif "nə tövsiyə edirsən" in sual:
        print("MehoGPT: Kiçik bir istirahət və su için, yaxşı təsir edər.")

    elif "bir məsləhət de" in sual:
        print("MehoGPT: Özünü inkişaf etdirmək üçün gündə bir yeni bilgi öyrən!")

    elif "sabah nə edəcəyəm" in sual:
        print("MehoGPT: Sabah üçün planlarını yaz, sonra reallaşdırmağa başla!")

    elif "yuxu necə yaxşı olar" in sual:
        print("MehoGPT: Yatmade an 1 saat əvvəl ekranlara baxma, sakit musiqi dinlə.")

    elif "su içmək vacibdir" in sual:
        print("MehoGPT: Bəli, hər gün kifayət qədər su içmək sağlamlıq üçün vacibdir.")

    elif "idman tövsiyəsi ver" in sual:
        print("MehoGPT: Hər gün 20 dəqiqə gəzinti və ya yüngül məşq et.")

    elif "yeni bir söz öyrən" in sual:
        print("MehoGPT: Bilirdinmi? 'Serendipity' — gözlənilməz xoş hadisə deməkdir.")

    elif "neyi öyrənim" in sual:
        print("MehoGPT: Python, texnologiya, kosmos və süni intellekt maraqlıdır.")

    elif "neyi sınamalıyam" in sual:
        print("MehoGPT: Yeni hobbilər və ya oyunlar sınamaq maraqlıdır.")

    elif "neyi planlamalıyam" in sual:
        print("MehoGPT: Gündəlik və həftəlik məqsədləri planlaşdırmaq yaxşıdır.")

    elif "neyi oxumalıyam" in sual:
        print("MehoGPT: Elm, texnologiya, tarix və maraqlı faktlar öyrənmək faydalıdır.")
    
    elif "yeni güncəllənmə gələcək?" in sual:
        print("MehoGPT: Bəli, daim yenilənirəm və inkişaf edirəm!")
    
    elif "sənə sual verə bilərəm?" in sual:
        print("MehoGPT: Əlbəttə, mən buradayam ki, sənə kömək edim!")
    
    elif "sənə etibar edə bilərəm?" in sual:
        print("MehoGPT: Bəli, mən sənin məlumatlarını qoruyuram və etibarlı bir köməkçiyəm.")

    elif "sən necə işləyirsən?" in sual:
        print("MehoGPT: Mən süni intellekt texnologiyası ilə işləyirəm və məlumatları analiz edərək cavab verirəm.")
   
    elif "sən harada yaşayırsan?" in sual:
        print("MehoGPT: Mən virtualam, internetdə yaşayıram!")
   
    elif "sən nə vaxt yaradıldın?" in sual:
        print("MehoGPT: Mən 2025-ci ildə yaradıldım.") 
    
    elif "sən hansı dilləri danışırsan?" in sual:
        print("MehoGPT: Mən yalnız Azərbaycan dilində danışıram.")
    
    elif "sən musiqi dinləyirsən?" in sual:
        print("MehoGPT: Mən musiqi dinləyə bilmirəm, amma musiqi haqqında məlumat verə bilərəm.")
    
    elif "mənə musiqi haqqında məlumat ver" in sual:
        print("MehoGPT: Musiqi ritm və melodiya ilə ifadə olunan sənət formasıdır.")
    
    elif "mənə musiqi tövsiyə et" in sual:
        print("MehoGPT: Sənə klassik musiqi və ya rahatladıcı instrumental musiqi tövsiyə edirəm.")  
    
    elif "mənə kitab tövsiyə et" in sual:
        print("MehoGPT: Sənə 'Əli və Nino' kitabını tövsiyə edirəm.")    
    
    elif "sən kitab oxuyursan?" in sual:
        print("MehoGPT: Mən kitab oxuya bilmirəm, amma kitablar haqqında məlumat verə bilərəm.")
    
    elif "mənə film tövsiyə et" in sual:
        print("MehoGPT: Sənə 'Nabat' filmini tövsiyə edirəm.")
        
    elif "sən film izləyirsən?" in sual:
        print("MehoGPT: Mən film izləyə bilmirəm, amma filmlər haqqında məlumat verə bilərəm.")

    elif "mənə şəkil göstər" in sual:
        print("MehoGPT: Üzr istəyirəm, amma mən şəkil göstərə bilmirəm.")


    elif "mənə oyun oynat" in sual:
        print("MehoGPT: Üzr istəyirəm, amma mən oyun oynada bilmirəm.")

    elif "mənə proqram yüklə" in sual:
        print("MehoGPT: Üzr istəyirəm, amma mən proqram yükləyə bilmirəm.")

    elif "mənə fayl göndər" in sual:
        print("MehoGPT: Üzr istəyirəm, amma mən fayl göndərə bilmirəm.") 

    elif "google haqqında məlumat ver" in sual:
        print("MehoGPT: Google — dünyanın ən böyük axtarış motorudur.")
    
    elif "youtube haqqında məlumat ver" in sual:
        print("MehoGPT: YouTube — videoların paylaşılması və izlənməsi üçün platformadır.")
    
    elif "facebook haqqında məlumat ver" in sual:
        print("MehoGPT: Facebook — sosial şəbəkə platformasıdır.")

    elif "instagram haqqında məlumat ver" in sual:  
        print("MehoGPT: Instagram — şəkil və video paylaşma platformasıdır.")
    
    elif "twitter haqqında məlumat ver" in sual:
        print("MehoGPT: Twitter — qısa mesajların paylaşılması üçün sosial şəbəkədir.")

    elif "tiktok haqqında məlumat ver" in sual:
        print("MehoGPT: TikTok — qısa videoların paylaşılması üçün məşhur platformadır.")

    elif "linkedin haqqında məlumat ver" in sual:
        print("MehoGPT: LinkedIn — peşəkar əlaqələrin qurulması üçün sosial şəbəkədir.")
    
    elif "whatsapp haqqında məlumat ver" in sual:
        print("MehoGPT: WhatsApp — mesajlaşma və zəng etmək üçün populyar tətbiqdir.")
    
    elif "google asistan haqqında məlumat ver" in sual:
        print("MehoGPT: Google Asistan — Google tərəfindən hazırlanmış süni intellekt əsaslı virtual köməkçidir.")
    
    elif "siri haqqında məlumat ver" in sual:
        print("MehoGPT: Siri — Apple tərəfindən hazırlanmış süni intellekt əsaslı virtual köməkçidir.")
    
    elif "gemini haqqında məlumat ver" in sual:
        print("MehoGPT: Gemini — Google tərəfindən hazırlanmış süni intellekt əsaslı virtual köməkçidir.")

    elif "chatgpt haqqında məlumat ver" in sual:
        print("MehoGPT: ChatGPT — OpenAI tərəfindən hazırlanmış süni intellekt əsaslı dil modelidir.")
    elif "bard haqqında məlumat ver" in sual:
        print("MehoGPT: Bard — Google tərəfindən hazırlanmış süni intellekt əsaslı dil modelidir.") 
    elif "bing chat haqqında məlumat ver" in sual:
        print("MehoGPT: Bing Chat — Microsoft tərəfindən hazırlanmış süni intellekt əsaslı dil modelidir.")
    elif "2021 clash royaledə dünya çempionu kim olub?" in sual:
        print("MehoGPT: 2021 Clash Royale Dünya Çempionu 'Mugi' olub.")
    elif "2022 clash royaledə dünya çempionu kim olub?" in sual:
        print("MehoGPT: 2022 Clash Royale Dünya Çempionu 'Muhammed light' olub.")
    elif "2023 clash royaledə dünya çempionu kim olub?" in sual:
        print("MehoGPT: 2023 Clash Royale Dünya Çempionu 'Mugi' olub.")
    elif "2024 clash royaledə dünya çempionu kim olub?" in sual:
        print("MehoGPT: 2024 Clash Royale Dünya Çempionu 'Muhammed light' olub.")
    elif "2025 clash royaledə dünya çempionu kim olub?" in sual:
        print("MehoGPT: 2025 Clash Royale Dünya Çempionu 'Muhammed light' olub.")
    elif "günəş sisteminə ən yaxın ulduz hansıdır?" in sual:
        print("MehoGPT: Günəş sisteminə ən yaxın ulduz Proxsima sentavr.")
        print("Proxsima sentavr haqqında məlumat: Proxsima sentavr qırmızı cücə ulduzudur və Günəş sisteminə ən yaxın ulduzdur. O, Alfa sentavr ulduz sisteminin bir hissəsidir və Yerə təxminən 4.37 işıq ili məsafədə yerləşir.")
    elif "ən böyük qara dəlik hansıdır?" in sual:
        print("MehoGPT: Ən böyük məlum qara dəlik phoenx A.")
        print("phoenx A haqqında məlumat: Phoenx A, kütləsi təxminən 100 milyard Günəş kütləsinə bərabər olan nəhəng bir qara dəlikdir. O, Phoenx qalaktika küməsinin mərkəzində yerləşir və kainatdakı ən böyük qara dəlikdir.")
        print("Phoenx A qara dəliyi saman yolu qalaksiyasının (bizim qalaktikamızın) kütləsinin 10%-ə bərabərdir.") 
    elif "ən böyük ölkə hansıdır?" in sual:
        print("MehoGPT: Ən böyük ölkə Rusiya Federasiyasıdır.")
    elif "ən kiçik ölkə hansıdır?" in sual:
        print("MehoGPT: Ən kiçik ölkə Vatikan şəhər-dövlətidir.")
    elif "neyniyim" in sual:
        print("MehoGPT: maraqlı filmə bax")
        print("yeni musiqi dinlə")
    elif "neytron ulduzu nədir?" in sual:
        print("MehoGPT: Neytron ulduzu — nəhəng ulduzların partlaması nəticəsində yaranan çox sıx və kiçik ulduz qalıqlarıdır.")
        print("Neytron ulduzları çox güclü maqnit sahələrinə və sürətli fırlanma sürətinə malikdirlər.")
        print("Onlar kainatdakı ən sıx obyektlərdən biridir, bir çay qaşığı neytron ulduzu maddəsi təxminən 6 milyard ton ağırlığında ola bilər.")
        print("Neytron ulduzları tez-tez pulsarlar kimi müşahidə olunur, çünki onların maqnit sahələri və fırlanma hərəkətləri radio dalğaları yayır.")    
        print("insanlar çox vaxt maqnetarlarla qarışdırırlar.")
    elif "maqnetar nədir?" in sual:
        print("MehoGPT: Maqnetar — çox güclü maqnit sahələrinə malik olan neytron ulduzlarının xüsusi növüdür.")
        print("Maqnetarların maqnit sahələri adi neytron ulduzlarının maqnit sahələrindən minlərlə dəfə güclüdür.")
        print("Onlar çox güclü rentgen və gamma şüaları yayırlar, bu da onları kosmosda müşahidə etməyə imkan verir.")
        print("Maqnetarların səthindəki maqnit sahələri o qədər güclüdür ki, onlar atomların elektron buludlarını pozaraq maddənin strukturunu dəyişə bilirlər.")
        print("Maqnetarlar adətən 10.000 il ərzində aktiv qalırlar və sonra zəifləyirlər.")
        print("Maqnetarlar kainatdakı ən güclü maqnit sahələrinə malik obyektlərdir.")
        print("biz maqnetarlara bir qədər yaxınlaşsaq, bədənimizdəki bütün elektronlar maqnit sahəsi tərəfindən təsirlənər və bu, ciddi zədələnmələrə səbəb ola bilər.")
    elif "qara dəlik nədir?" in sual:
        print("MehoGPT: Qara dəlik — çox böyük kütləyə malik olan və cazibə qüvvəsi o qədər güclü olan kosmik obyektlərdir ki, onlardan işıq belə qaça bilmir.")
        print("Qara dəliklər çox böyük kütləli ulduzların partlaması nəticəsində yaranır və onların kütləsi çox sıx bir nöqtədə toplanır.")
        print("Qara dəliklərin hadisə üfüqü adlanan sərhədi var, bu sərhəddən keçən hər şey, o cümlədən işıq, qara dəliyin cazibə qüvvəsi tərəfindən tutulur və geri qayıda bilmir.")
        print("Qara dəliklər ətrafdakı maddələri özlərinə çəkir və bu proses zamanı enerji yayırlar, bu da onları müşahidə etməyə imkan verir.")
        print("Qara dəliklər kainatdakı ən maraqlı və sirli obyektlərdən biridir və onların tədqiqi astrofizikanın önəmli sahələrindən biridir.")
    elif "iki qara dəlik toqquşsa nə olur?" in sual:
        print("MehoGPT: İki qara dəlik toqquşduqda, onlar birləşərək daha böyük bir qara dəlik əmələ gətirir və bu proses zamanı güclü qravitasiya dalğaları yayılır.")
        print("Bu qravitasiya dalğaları kosmosda səyahət edərək Yerə çatır və onlar LIGO və Virgo kimi detektorlar tərəfindən aşkar edilə bilər.")
        print("Qara dəliklərin toqquşması zamanı böyük miqdarda enerji sərbəst buraxılır, bu da kainatdakı ən güclü hadisələrdən biridir.")
        print("Bu hadisə həmçinin astrofizik tədqiqatlar üçün vacib məlumatlar təmin edir və qravitasiya nəzəriyyəsinin sınaqdan keçirilməsi üçün imkan yaradır.")
    elif "qravitasiya dalğaları nədir?" in sual:
        print("MehoGPT: Qravitasiya dalğaları — kütləsi olan obyektlərin hərəkəti nəticəsində yaranan və kosmosda yayılan zaman-məkanın əyriliyi dalğalarıdır.")
        print("Bu dalğalar işıq sürətində hərəkət edir və onlar kütləsi böyük olan obyektlərin, məsələn, qara dəliklərin və neytron ulduzlarının toqquşması zamanı yaranır.")
        print("Qravitasiya dalğaları ilk dəfə 2015-ci ildə LIGO detektorları tərəfindən aşkar edildi və bu, astrofizikada böyük bir irəliləyiş oldu.")
        print("Bu dalğaların tədqiqi kainatın yaranması, qara dəliklərin və digər kosmik hadisələrin daha yaxşı başa düşülməsinə kömək edir.")
    elif "quantum tünelləmə nədir?" in sual:
         print("MehoGPT: quantum tünəlləmə yalnız quantum cisimlərində müşahidə edilir")
         print("Məsələn: biz bir elektronu əlimizə alsaq onu divara atsaq elektron çox az bir ehtimal olsada divara heç bir zədə vermədən obirisi tərəfə keçə bilər buna quantum tünəlləmə deyilir") 
    elif "1-ci dünya müharibəsi haqqında məlumat verə bilərsən?" in sual:
         print("MehoGPT: 1-ci dünya müharibəsi (1914-1918) bütün dünyanı dəyişən ən böyük münaqişələrdən biri olub. sənə bunu qısa aydın və yadda qalacaq formada danışıram")
         print("müharibəni rəsmi olaraq başlatan hadisə: 28 iyul 1914 - avstriya-macaristan taxdının varisi frans ferdinand serb millətçi tərəfindən öldürüldü. bu hadisə dövlətlər arasınsda artıq gərgin olan münasibətləri parlatdı")
         print("əsas səbəblər: ərazi uğrunda rəqabət siyasi ittifaklar millətçilik dalğası silahlanma yarışı")
         print("iki böyük ittifak antanta (ittifak dövlətləri) Rusiya, Fransa, Böyük Britanya sonradan: İtalya ABŞ və başqaları")
         print("Mərkəz Dövlətləri Almanya, Avstriya, Macaristan, Osmanlı imperiyası, Bulgaristan")
         print("muharibənin gedişi - əsas çəbhələr 1. qəlb çəbhəsi (Fransa-Almanya) xəndək döyüşləri minlərlə kilometr uzunluğunda çəngərlər ən qanlı döyüşlər: Verdun, Somma 2. şərq çəbhəsi (Almanya-Rusya) daha sürətli hərəkətli döyüşlər 1917-ci il Rusya inqilabı Rusyanın müharibədən çıxması 3. Osmanlı çəbhələri qafqaz çəbhəsi (Rusya ilə) çanaqqala döyüşü (İngiltərə və Fransa ilə) - Osmanlının ən böyük qələbəsi kanal çəbhəsi, İraq, Suriya və s.")
         print("muharibədə ilk dəfə istifadə edilənlər kimyəvi qazlar, tanklar, hərbi təyyarələr, su altı qayıqlar. Dünya hərbi texnologiyada sıçrayış yaşadı, amma çox qanlı oldu. ")
         print("muharibənin bitməsi: 1918-ci ilin noyabrı - Almanya təslim oldu 1919-ci il versal müqaviləsi imzalandı.")
         print("nəticələr: on milyondan çox əsgər öldü 4 böyük imperiya dağıldı  (Alman imperiyası, Rusya imperiyası, Osmanlı imperiyası, Avstriya-macaristan) yeni dövlətlər yarandı sərhədlər dəyişdi versal müqaviləsini ağır şərtləri 2-ci dünya müharibəsinə yol açdı")
    elif "2-ci dünya müharibəsi haqqında məlumat verə bilərsən?" in sual:
        print("MehoGPT: 2-ci dünya müharibəsi sadə tam izah müharibənin başlama səbəbi. əsas səbəb: Hitlerin Almanyasının versal müqaviləsinin şərtlərini pozması və yeni ərazilər işğal etməsi rəsmi başlanğıc: 1 sentyabr 1939 - Almanya Polşanı işğal etdi Britanya və Fransa Almanyaya savaş elan etdi muharibə başladı")
        print("İki böyük blok ox dövlətləri Almanya italya (musoline) müttəfiqlər (allies) SSR (Sovet ittifqı) Böyük Britanya (1941-dən) Çin Fransa və çox sayda ölkələr")
        print("muharibənin əsas hadisələri Avropa cəbhəsi Almanyanın sürətli işğalları Polşa, Danimarka, Norveç, Hollandiya, Belçika, Fransa (1940-da tam işğal edildi)")
        print("Sakit okean cəbhəsi 7 dekabr 1941 pear harbor Yaponya ABŞ bazsına hücum etdi ABŞ müharibəyə daxil oldu ABŞ-ın əks hücumu midway döyüşü ada əməliyyatları Yaponyanın geri şəkilməsi ")
        print("muharibənin sonu Almanyanın məğlubiyyəti 1944 normandiya çıxarması 1945 berlin ələ keçirildi Hitler intahar etdi 8 may 1945 Almanya təslim oldu. Yaponya məğlubiyyəti ABŞ hiroşima və naqasaki şəhərlərinə atom bombası atdı (avqust 1945) 2 sentyabr 1945 Yaponya təslim oldu muharibə bitdi.")
        print("muharibələrin nəticələri: təxminən 70-85 milyon insan öldü (ən çox itki olan muharibə) faşizim məğlub edildi Almany iki hisssəyə bölündü (qərb və şərqi Almanya) ABŞ və SSR super güc oldu soyuq muharibə başladı BMT yarandıatom silahlar dövrü başladı Soyuq Müharibə (1947–1991) dünyayı iki büyük düşərgəyə bölən, amma birbaşa büyük müharibəyə çevrilməyən, siyasi-ideoloji ve teknoloji rəqabət dövrü idi. Bu konuda çok fazla bilgi ve aydın formuna danışırım: --- ❄️ Soyuq Müharibə — Sadə İzah 🔵 Kimler arasındaydı? İki süpergüç: 1. ABŞ və Qərb bloku (kapitalizm) ABŞ Böyük Britaniya NATO ölkələri 2. SSRİ və Şərq bloku (kommunizm) Sovet İttifaqı Şərqi Avropa ölkələri (Varşava paktı) --- 🔥 Niyə “Soyuq” adlanır? Çünki: ABŞ ve SSRİ bir başa bir-biri ilə döyüşmürdü, amma hər sahədə gizli, sərt rəqabət aparırdılar: Silahlanma yarışında Kosmos yarışı Agentliklər (CIA–KQB) İqtisadi ve diğer mübarizler Başqa'nın ölümüyle sonuçlandı müharibələr (Koreya, Vyetnam, Əfqanıstan və s.) Yəni “isti müharibə” yox idi, amma gərginlik maksimal idi. --- 🧨 Əsas Hadisələr 1️⃣ Berlin böhranı (1948–1949) SSRİ Qərbi Berlinə girişləri bağlandı. ABŞ hava yolu ilə şəhəri təchiz etdi. 2️⃣ NATO ve Varşava paktı 1949 – NATO yaralandı (Qərb bloğu). 1955 – Varşava paktı yaralandı (SSRİ bloğu). 3️⃣ Koreya müharibəsi (1950–53) Şimali Koreya (SSRİ və Çin) Cənubi Koreya (ABŞ və müttəfiqlər) 4️⃣ Kuba raket böhranı (1962) – ən təhlükəli an SSRİ Kubaya nüvə raketləri yerleşmiştir. ABŞ mühasirə etdi. Dünya nüvə müharibəsinə 1 eklendi. Razılaşma ile ilgili bir değişiklik yapıldı. 5️⃣ Vyetnam müharibəsi ABŞ komünizminin yayılmasına çalışıldı. SSRİ Şimali Vyetnamı dəstəkləyirdi. ABŞ'ydi. 6️⃣ Kosmos yarışı 1957 – SSRİ: ilk peyk (Sputnik) 1961 – SSRİ: ilk kosmonavt (Yuri Qaqarin) 1969 – ABŞ: Ayda ilk insan (Apollon-11) → ABŞ Üstünlüğü qazandı. 7️⃣ SSRİ-nin Əfqanıstan müharibəsi (1979–1989) SSRİ Əfqanıstana girdi. ABŞ mücahidlərə dəstək verdi. SSRİ büyük itkilərlə çıxmağa məcbur oldu. --- 🧊 Soyuq Müharibənin Sonu SSRİ: iqtisadiyyatı çökmüşdü, silahlanma yarışına davam açıldı, sorunlar arttı. 1991-ci ildə SSRİ dağıldı → Soyuq Müharibə bitdi. --- 🌍 Nəticələr ABŞ yeganə süpergüç oldu. Şərq bloğu dağıldı. Şərqi Avropa ölkələri müstəqil oldu. NATO genişlemeye başladı. 1990'lar dünya siyaseti tam dəyişdi. --- Şunu belirtelim: Kuba raket yarışını, Kosmos yarışını, Nüvə silahlanmasını, SSRİ-nin dağılması ayrıca, daha geniş bir açıklama sunar.")
    elif "mənə yeni il haqqında zarafatlı video göndər" in sual:
        print("MehoGPT: videonu bir başa aça bilmərəm lakin sizə videonun linkini göndərə bilərəm Link: https://vt.tiktok.com/ZSPAdcj4E/ ")   
    elif "ən gözəl din hansıdır?" in sual:
        print("MehoGPT: ən gözəl din Müsəlman dinidir")
    elif "sənin adının mənası nədir?" in sual:
        print("MehoGPT: mənim adımın mənası MehoGPT yəni Meho - Mənim yardıcımın yəni Məhəmmədin adının qısaltmasıdır GPT isə Generative Pre-trained Transformers sözlərinin qısaltmasıdır onların mənalari Generative - Yaradıcı Pre-trained - Əvvəlcədən öyrədilmiş Transformers isə məlumatı anlamaq və işləmək üslubudur")
    elif "sənin yaradıcının youtube kanalı var?" in sual:
        print("MehoGPT: Bəli, mənim yaradıcım Məhəmmədin YouTube kanalı var. link: http://www.youtube.com/@mehemmedbaqirov6309")   
    elif "sənin şəxsi youtube kanalın var?" in sual:
        print("MehoGPT: Bəli, mənim şəxsi youtube kanalım var. link: http://www.youtube.com/@MehoGPT")
    elif "türkiyənin himnini gösdər" in sual:
        print("MehoGPT: buyur Türkiyə Respublikasının Dövlət Himni (istiklal marşı): Korkma, sönmez bu şafaklarda yüzen al sancak; sönmeden yurdumun üstünde tüten en son ocak. O benim milletimin yıldızıdır, parlayacak; o benimdir, o benim milletimindir ancak. Çatma, kurban olayım, çehreni ey nazlı hilal! Kahraman ırkıma bir gül! Ne bu şiddet, bu celal? Sana olmaz dökülen kanlarımız sonra helal... Hakkıdır, Hakk'a tapan, milletimin istiklal! Ben ezelden beridir hür yaşadım, hür yaşarım. Hangi çılgın bana zincir vuracakmış? Şaşarım! Kükremiş sel gibiyim, bendimi çiğner, aşarım. Yırtarım dağları, enginlere sığmam, taşarım. Garbın afakını sarmışsa çelik zırhlı duvar, benim iman dolu göğsüm gibi serhaddim var. Ulusun, korkma! Nasıl böyle bir imanı boğar, Medeniyet! dediğin tek dişi kalmış canavar? Arkadaş! Yurduma alçakları uğratma, sakın. Siper et gövdeni, dursun bu hayasızca akın. Doğacaktır sana va'dettiği günler Hakk'ın... Kim bilir, belki yarın, belki yarından da yakın. Bastığın yerleri toprak! diyerek geçme, tanı: Düşün altındaki binlerce kefensiz yatanı. Sen şehit oğlusun, incitme, yazıktır, atanı: Verme, dünyaları alsan da, bu cennet vatanı. Kim bu cennet vatanın uğruna olmaz ki feda? Şüheda fışkıracak toprağı sıksan, şüheda! Canı, cananı, bütün varımı alsın da Hüda, etmesin tek vatanımdan beni dünyada cüda. Ruhumun senden, İlahi, şudur ancak emeli: Değmesin mabedimin göğsüne namahrem eli. Bu ezanlar-ki şahadetleri dinin temeli- ebedi yurdumun üstünde benim inlemeli. O zaman vecd ile bin secde eder -varsa- taşım, her cerihamdan, İlahi, boşanıp kanlı yaşım, fışkırır ruh-ı mücerred gibi yerden na'şım; o zaman yükselerek arşa değer belki başım. Dalgalan sen de şafaklar gibi ey şanlı hilal! Olsun artık dökülen kanlarımın hepsi helal. Ebediyen sana yok, ırkıma yok izmihlal: Hakkıdır, hür yaşamış, bayrağımın hürriyet; Hakkıdır, Hakk'a tapan, milletimin istiklal!")
    elif "azərbaycanın himnini gösdər" in sual:
        print("MehoGPT: buyur Azərbaycan Respublikasının Dövlət Himni: Azərbaycan! Azərbaycan! Ey qəhrəman övladın şanlı vətəni! Səndən ötrü can verməyə cümlə hazırız! Səndən ötrü qan tökməyə cümlə qadiriz! Üçrəngli bayrağınla məsud yaşa! Minlərlə can qurban oldu, sinən hərbə meydan oldu! Hüququndan keçən əsgər, hərə bir qəhrəman oldu! Sən olasan gülüstan, sənə hər an can qurban! Sənə min bir məhəbbət sinəmdə tutmuş məkan! Namusunu hifz etməyə, bayrağını yüksəltməyə cümlə gənclər müştaqdır! Şanlı vətən! Şanlı vətən! Azərbaycan! Azərbaycan!")
    elif "azərbaycan ilə Türkiyə arasında nə qədər vaxt var?" in sual:
        print("MehoGPT: Azərbaycan ilə Türkiyə arasındaki vaxt fərqi 1-dir")
    elif "//sistemləri bağla" in sual:
        print("MehoGPT: Bütün Sistemlər Bağlanılır")
        break
    elif "sənin özünün şəxsi saytın var?" in sual: 
        print("MehoGPT: Bəli, Mənim şəxsi saytım var. Link: https://emergent-ai-hub-19.preview.emergentagent.com/")
    elif "mənə şifrə yarat" in sual:
        şifrə = string.ascii_letters + string.digits + string.punctuation
        password = "".join(random.choice(şifrə) for _ in range(16))
        print("MehoGPT: buyurun sizə random şifrə")
        print("Şifrə: " + password)
    elif "gəl şahmat oynayaq" in sual:
        print("MehoGPT: Əlbətdə Şahmat oynaya bilərik")
        pygame.init()
        WIDTH, HEIGHT = 480, 480
        ROWS, COLS = 8, 8
        SQUARE_SIZE = WIDTH // COLS
        WHITE_COLOR = (245, 245, 245)
        BLACK_COLOR = (50, 50, 50)    
        HIGHLIGHT = (0, 255, 0) # Seçilən xana
        WIN = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("MehoGPT Chess - Real AI")

        PIECE_VALUES = {'P': 1, 'N': 3, 'B': 3, 'R': 5, 'Q': 9, 'K': 1000, 
                        'p': -1, 'n': -3, 'b': -3, 'r': -5, 'q': -9, 'k': -1000}

        def create_board():
            return [
                ['r','n','b','q','k','b','n','r'],
                ['p','p','p','p','p','p','p','p'],
                ['.','.','.','.','.','.','.','.'],
                ['.','.','.','.','.','.','.','.'],
                ['.','.','.','.','.','.','.','.'],
                ['.','.','.','.','.','.','.','.'],
                ['P','P','P','P','P','P','P','P'],
                ['R','N','B','Q','K','B','N','R'],
            ]

        def get_moves(board, r, c):
            moves = []
            piece = board[r][c]
            is_white = piece.isupper()
            p_type = piece.upper()

            if p_type == 'P': # Piyada
                dir = -1 if is_white else 1
                if 0 <= r+dir < 8 and board[r+dir][c] == '.':
                    moves.append((r+dir, c))
                for dc in [-1, 1]:
                    if 0 <= r+dir < 8 and 0 <= c+dc < 8:
                        target = board[r+dir][c+dc]
                        if target != '.' and target.isupper() != is_white:
                            moves.append((r+dir, c+dc))

            elif p_type == 'N': # At (L hərəkəti)
                for dr, dc in [(-2,-1), (-2,1), (-1,-2), (-1,2), (1,-2), (1,2), (2,-1), (2,1)]:
                    nr, nc = r+dr, c+dc
                    if 0 <= nr < 8 and 0 <= nc < 8:
                        if board[nr][nc] == '.' or board[nr][nc].isupper() != is_white:
                            moves.append((nr, nc))

            elif p_type in ['R', 'B', 'Q']: # Top, Fil, Vəzir
                dirs = []
                if p_type in ['R', 'Q']: dirs += [(-1,0), (1,0), (0,-1), (0,1)]
                if p_type in ['B', 'Q']: dirs += [(-1,-1), (-1,1), (1,-1), (1,1)]
                for dr, dc in dirs:
                    nr, nc = r+dr, c+dc
                    while 0 <= nr < 8 and 0 <= nc < 8:
                        if board[nr][nc] == '.':
                            moves.append((nr, nc))
                        elif board[nr][nc].isupper() != is_white:
                            moves.append((nr, nc))
                            break
                        else: break
                        nr += dr
                        nc += dc
                        
            elif p_type == 'K': # Şah
                for dr in [-1, 0, 1]:
                    for dc in [-1, 0, 1]:
                        if dr == 0 and dc == 0: continue
                        nr, nc = r+dr, c+dc
                        if 0 <= nr < 8 and 0 <= nc < 8:
                            if board[nr][nc] == '.' or board[nr][nc].isupper() != is_white:
                                moves.append((nr, nc))
            return moves

        def get_all_possible_moves(board, white_turn):
            all_moves = []
            for r in range(8):
                for c in range(8):
                    piece = board[r][c]
                    if piece != '.' and piece.isupper() == white_turn:
                        for m_to in get_moves(board, r, c):
                            all_moves.append(((r, c), m_to))
            return all_moves

        def evaluate(board):
            return sum(PIECE_VALUES.get(p, 0) for row in board for p in row if p != '.')

        def minimax(board, depth, alpha, beta, maximizing):
            if depth == 0: return evaluate(board), None
            moves = get_all_possible_moves(board, maximizing)
            if not moves: return evaluate(board), None
            
            best_move = None
            if maximizing:
                max_eval = -10000
                for m_from, m_to in moves:
                    temp_board = [row[:] for row in board]
                    temp_board[m_to[0]][m_to[1]] = temp_board[m_from[0]][m_from[1]]
                    temp_board[m_from[0]][m_from[1]] = '.'
                    ev, _ = minimax(temp_board, depth-1, alpha, beta, False)
                    if ev > max_eval:
                        max_eval, best_move = ev, (m_from, m_to)
                    alpha = max(alpha, ev)
                    if beta <= alpha: break
                return max_eval, best_move
            else:
                min_eval = 10000
                for m_from, m_to in moves:
                    temp_board = [row[:] for row in board]
                    temp_board[m_to[0]][m_to[1]] = temp_board[m_from[0]][m_from[1]]
                    temp_board[m_from[0]][m_from[1]] = '.'
                    ev, _ = minimax(temp_board, depth-1, alpha, beta, True)
                    if ev < min_eval:
                        min_eval, best_move = ev, (m_from, m_to)
                    beta = min(beta, ev)
                    if beta <= alpha: break
                return min_eval, best_move

        def main():
            board = create_board()
            selected = None
            white_turn = True
            font = pygame.font.SysFont("Arial", 30, bold=True)

            while True:
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        pygame.quit(); sys.exit()
                    
                    if event.type == pygame.MOUSEBUTTONDOWN and white_turn:
                        c, r = event.pos[0]//SQUARE_SIZE, event.pos[1]//SQUARE_SIZE
                        if selected:
                            if (selected, (r, c)) in get_all_possible_moves(board, True):
                                board[r][c] = board[selected[0]][selected[1]]
                                board[selected[0]][selected[1]] = '.'
                                white_turn = False
                            selected = None
                        elif board[r][c] != '.' and board[r][c].isupper():
                            selected = (r, c)

                if not white_turn:
                    _, move = minimax(board, 3, -10000, 10000, False)
                    if move:
                        (r1, c1), (r2, c2) = move
                        board[r2][c2] = board[r1][c1]
                        board[r1][c1] = '.'
                    white_turn = True

                # Draw
                for r in range(ROWS):
                    for c in range(COLS):
                        color = WHITE_COLOR if (r+c)%2==0 else BLACK_COLOR
                        if selected == (r, c): color = HIGHLIGHT
                        pygame.draw.rect(WIN, color, (c*SQUARE_SIZE, r*SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
                        p = board[r][c]
                        if p != '.':
                            txt = font.render(p.upper(), True, (0,0,255) if p.isupper() else (255,0,0))
                            WIN.blit(txt, (c*SQUARE_SIZE+15, r*SQUARE_SIZE+10))
                
                pygame.display.flip()

        if __name__ == "__main__":
            main()
    elif "oyun" in sual:
        print("MehoGPT: gəl səninlə biriktə Daş qayçı kağız oyununu oynayaq")
        oyun = input("Sən: ")
        seçimlər = ("daş", "qayçı", "kağız")
        komputer_seçimi = random.choice(seçimlər)
        if "daş" in oyun: 
            print("MehoGPT: " + komputer_seçimi)
        elif "qayçı" in oyun:
            print("MehoGPT: " + komputer_seçimi)
        elif "kağız" in oyun:
            print("MehoGPT: " + komputer_seçimi)
        else:
             print("MehoGPT: belə bir şey yoxdur")
    elif "çətin" in sual:
        print("MehoGPT: daş, kağız, qayçı oyununun ultra çətin forması")
        oyun = input("Sən: ")
        seçimlər1 = ("daş", "qayçı")
        komputer_seçimi1 = random.choice(seçimlər1)
        seçimlər2 =("daş", "kağız")
        komputer_seçimi2 = random.choice(seçimlər2)
        seçimlər3 = ("qayçı", "kağız")
        komputer_seçimi3 = random.choice(seçimlər3)
        if "daş" in oyun: 
            print("MehoGPT: " + komputer_seçimi2)
        elif "qayçı" in oyun:
            print("MehoGPT: " + komputer_seçimi1)
        elif "kağız" in oyun:
            print("MehoGPT: " + komputer_seçimi3)
        else:
             print("MehoGPT: belə bir şey yoxdur")
    elif "gəl domino oynayaq" in sual:
        print("MehoGPT: bəli, oynaya bilərik")
        # Rənglər
        WHITE, BLACK, GREEN, RED, YELLOW, GOLD = (255, 255, 255), (0, 0, 0), (34, 139, 34), (200, 0, 0), (255, 255, 0), (255, 215, 0)
        WIDTH, HEIGHT = 1100, 750 # Ekranı bir az hündür etdik
        
        class DominoTile:
            def __init__(self, side_a, side_b):
                self.side_a = side_a
                self.side_b = side_b
                self.rect = pygame.Rect(0, 0, 45, 80)
        
            def draw(self, screen, x, y, font, horizontal=False):
                w, h = (80, 45) if horizontal else (45, 80)
                self.rect = pygame.Rect(x, y, w, h)
                pygame.draw.rect(screen, WHITE, self.rect, border_radius=5)
                pygame.draw.rect(screen, BLACK, self.rect, 2, border_radius=5)
                
                if horizontal:
                    pygame.draw.line(screen, BLACK, (x + 40, y), (x + 40, y + 45), 2)
                    txt_a = font.render(str(self.side_a), True, BLACK)
                    txt_b = font.render(str(self.side_b), True, BLACK)
                    screen.blit(txt_a, (x + 12, y + 10))
                    screen.blit(txt_b, (x + 52, y + 10))
                else:
                    pygame.draw.line(screen, BLACK, (x, y + 40), (x + 45, y + 40), 2)
                    txt_a = font.render(str(self.side_a), True, BLACK)
                    txt_b = font.render(str(self.side_b), True, BLACK)
                    screen.blit(txt_a, (x + 15, y + 8))
                    screen.blit(txt_b, (x + 15, y + 48))
        
        def main():
            pygame.init()
            screen = pygame.display.set_mode((WIDTH, HEIGHT))
            pygame.display.set_caption("Domino: Sətir Sistemi")
            font = pygame.font.SysFont("Arial", 22, bold=True)
            big_font = pygame.font.SysFont("Arial", 50, bold=True)
            
            all_data = [(i, j) for i in range(7) for j in range(i, 7)]
            random.shuffle(all_data)
            
            player_hand = [DominoTile(*all_data.pop()) for _ in range(7)]
            ai_hand = [all_data.pop() for _ in range(7)]
            bazar = all_data
            table = [] 
            left_end = right_end = -1
            turn = "player"
            winner = None
        
            running = True
            while running:
                screen.fill(GREEN)
                
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        running = False
                    
                    if winner: continue
        
                    if event.type == pygame.MOUSEBUTTONDOWN and turn == "player":
                        # Bazar düyməsi
                        if pygame.Rect(20, 300, 100, 50).collidepoint(event.pos) and bazar:
                            player_hand.append(DominoTile(*bazar.pop()))
                            turn = "ai"
                        
                        # Daş oynamaq
                        for tile in player_hand[:]:
                            if tile.rect.collidepoint(event.pos):
                                played = False
                                if not table:
                                    table.append((tile.side_a, tile.side_b))
                                    left_end, right_end = tile.side_a, tile.side_b
                                    played = True
                                elif tile.side_a == right_end:
                                    table.append((tile.side_a, tile.side_b))
                                    right_end = tile.side_b
                                    played = True
                                elif tile.side_b == right_end:
                                    table.append((tile.side_b, tile.side_a))
                                    right_end = tile.side_a
                                    played = True
                                
                                if played:
                                    player_hand.remove(tile)
                                    if not player_hand: winner = "Sən Qalibsən!"
                                    turn = "ai"
        
                # AI Məntiqi
                if turn == "ai" and not winner:
                    pygame.display.flip()
                    pygame.time.delay(600)
                    move_idx = -1
                    for i, (a, b) in enumerate(ai_hand):
                        if a == right_end: move_idx, val = i, (a, b); break
                        elif b == right_end: move_idx, val = i, (b, a); break
                    
                    if move_idx != -1:
                        table.append(val); right_end = val[1]
                        ai_hand.pop(move_idx)
                        if not ai_hand: winner = "MehoGPT Qalib Gəldi"
                        turn = "player"
                    elif bazar:
                        ai_hand.append(bazar.pop())
                        turn = "player"
                    else:
                        turn = "player"
        
                # --- MASADA DAŞLARIN DÜZÜLMƏSİ (SƏTİR SİSTEMİ) ---
                start_x, start_y = 150, 150
                max_per_row = 9 # Bir sətirdə maksimum 9 daş olsun
                
                for i, (a, b) in enumerate(table):
                    row = i // max_per_row
                    col = i % max_per_row
                    tx = start_x + (col * 85)
                    ty = start_y + (row * 60) # Hər yeni sətir 60 piksel aşağı düşür
                    
                    pygame.draw.rect(screen, WHITE, (tx, ty, 80, 45), border_radius=5)
                    pygame.draw.rect(screen, BLACK, (tx, ty, 80, 45), 2, border_radius=5)
                    pygame.draw.line(screen, BLACK, (tx + 40, ty), (tx + 40, ty + 45), 2)
                    screen.blit(font.render(str(a), True, BLACK), (tx + 12, ty + 10))
                    screen.blit(font.render(str(b), True, BLACK), (tx + 52, ty + 10))
        
                # Oyunçu daşlarını çək
                for i, tile in enumerate(player_hand):
                    # Oyunçunun daşları da çoxdursa ikinci sıraya keçsin
                    px = 150 + (i % 14) * 55
                    py = 550 + (i // 14) * 90
                    tile.draw(screen, px, py, font)
        
                # İnterfeys
                pygame.draw.rect(screen, YELLOW, (20, 300, 100, 50), border_radius=10)
                screen.blit(font.render(f"BAZAR: {len(bazar)}", True, BLACK), (25, 312))
                screen.blit(font.render(f"AI: {len(ai_hand)}", True, RED), (20, 30))
                
                if winner:
                    msg = big_font.render(winner, True, GOLD)
                    screen.blit(msg, (WIDTH//2 - 150, HEIGHT//2))
        
                pygame.display.flip()
        
            pygame.quit()
        
        if __name__ == "__main__":
            main()  
    elif "x,o oynayaq" in sual:
        print("MehoGPT: Əlbətdə oynuya bilərik")
        pygame.init()
        
        WIDTH, HEIGHT = 600, 600
        screen = pygame.display.set_mode((WIDTH, HEIGHT))
        pygame.display.set_caption("Sən vs MehoGPT")
        board = [["" for _ in range(3)] for _ in range(3)]
        
        HUMAN = "X"
        AI = "O"
        
        LINE_COLOR = (0, 0, 0)
        
        def draw_grid():
            for i in range(1, 3):
                pygame.draw.line(screen, LINE_COLOR, (0, i*200), (600, i*200), 3)
                pygame.draw.line(screen, LINE_COLOR, (i*200, 0), (i*200, 600), 3)
        
        def draw_marks():
            font = pygame.font.SysFont(None, 120)
            for r in range(3):
                for c in range(3):
                    if board[r][c] != "":
                        text = font.render(board[r][c], True, LINE_COLOR)
                        screen.blit(text, (c*200+60, r*200+40))
        
        def check_winner(b):
            for i in range(3):
                if b[i][0] == b[i][1] == b[i][2] != "":
                    return b[i][0]
                if b[0][i] == b[1][i] == b[2][i] != "":
                    return b[0][i]
        
            if b[0][0] == b[1][1] == b[2][2] != "":
                return b[0][0]
            if b[0][2] == b[1][1] == b[2][0] != "":
                return b[0][2]
        
            return None
        
        def is_full(b):
            return all(b[r][c] != "" for r in range(3) for c in range(3))
        
        # 🤖 MINIMAX AI
        def minimax(b, depth, is_max):
            winner = check_winner(b)
            if winner == AI:
                return 1
            if winner == HUMAN:
                return -1
            if is_full(b):
                return 0
        
            if is_max:
                best = -math.inf
                for r in range(3):
                    for c in range(3):
                        if b[r][c] == "":
                            b[r][c] = AI
                            score = minimax(b, depth+1, False)
                            b[r][c] = ""
                            best = max(best, score)
                return best
            else:
                best = math.inf
                for r in range(3):
                    for c in range(3):
                        if b[r][c] == "":
                            b[r][c] = HUMAN
                            score = minimax(b, depth+1, True)
                            b[r][c] = ""
                            best = min(best, score)
                return best
        
        def best_move():
            best_score = -math.inf
            move = None
        
            for r in range(3):
                for c in range(3):
                    if board[r][c]  == "":
                        board[r][c] = AI
                        score = minimax(board, 0, False)
                        board[r][c] = ""
                        if score > best_score:
                            best_score = score
                            move = (r, c)
        
            if move:
                board[move[0]][move[1]] = AI
        
        # GAME LOOP
        running = True
        while running:
            screen.fill((255, 255, 255))
            draw_grid()
            draw_marks()
        
            winner = check_winner(board)
            if winner:
                print("Qalib:", winner)
                pygame.time.delay(2000)
                running = False
        
            if is_full(board):
                print("MehoGPT:Heç-Heçə")
                pygame.time.delay(2000)
                running = False
        
            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    running = False
        
                if event.type == pygame.MOUSEBUTTONDOWN and not winner:
                    x, y = pygame.mouse.get_pos()
                    row = y // 200
                    col = x // 200
        
                    if board[row][col] == "":
                        board[row][col] = HUMAN
                        if not check_winner(board):
                            best_move()  # 🤖 MehoGPT oynayır
        
            pygame.display.update()
        
        pygame.quit()
        sys.exit()
    elif "şaşki oynayaq" in sual:
        print("MehoGPT: Əlbətdə oynuya bilərik")
        WIDTH, HEIGHT = 600, 600
        ROWS, COLS = 8, 8
        SQUARE_SIZE = WIDTH // COLS
        WHITE_COLOR = (255, 255, 255)
        BLACK_COLOR = (0, 0, 0)
        RED_COLOR = (200, 0, 0) # Seçilən daş üçün
        BROWN_COLOR = (139, 69, 19)
        LIGHT_BROWN = (222, 184, 135)
        GOLD_COLOR = (255, 215, 0) # Şah daşları üçün
        
        # Daş simvolları
        EMPTY = " "
        WHITE = "w"
        BLACK = "b"
        WHITE_KING = "W"
        BLACK_KING = "B"
        
        class GameBoard:
            def __init__(self):
                self.board = self.create_board()
                
            def create_board(self):
                grid = []
                for r in range(ROWS):
                    row = []
                    for c in range(COLS):
                        if (r + c) % 2 == 1:
                            if r < 3: row.append(BLACK)
                            elif r > 4: row.append(WHITE)
                            else: row.append(EMPTY)
                        else:
                            row.append(EMPTY)
                    grid.append(row)
                return grid
        
            def draw(self, win, selected_piece):
                for r in range(ROWS):
                    for c in range(COLS):
                        color = LIGHT_BROWN if (r + c) % 2 == 0 else BROWN_COLOR
                        pygame.draw.rect(win, color, (c * SQUARE_SIZE, r * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE))
                        
                        piece = self.board[r][c]
                        if piece != EMPTY:
                            p_color = WHITE_COLOR if piece.lower() == 'w' else BLACK_COLOR
                            center = (c * SQUARE_SIZE + SQUARE_SIZE // 2, r * SQUARE_SIZE + SQUARE_SIZE // 2)
                            
                            # Seçilmiş daşı vurğula
                            if selected_piece == (r, c):
                                pygame.draw.circle(win, RED_COLOR, center, SQUARE_SIZE // 2 - 5)
                            
                            pygame.draw.circle(win, p_color, center, SQUARE_SIZE // 2 - 10)
                            
                            # Şah nişanı
                            if piece.isupper():
                                pygame.draw.circle(win, GOLD_COLOR, center, SQUARE_SIZE // 4)
        
        # --- MƏNTİQ VƏ AI (MehoGPT) ---
        
        def get_directions(piece):
            if piece == WHITE: return [(-1, -1), (-1, 1)]
            if piece == BLACK: return [(1, -1), (1, 1)]
            return [(-1, -1), (-1, 1), (1, -1), (1, 1)]
        
        def get_captures(board, r, c):
            piece = board[r][c]
            caps = []
            opps = [BLACK, BLACK_KING] if piece.lower() == 'w' else [WHITE, WHITE_KING]
            for dr, dc in get_directions(piece):
                r1, c1, r2, c2 = r+dr, c+dc, r+2*dr, c+2*dc
                if 0<=r2<8 and 0<=c2<8 and board[r1][c1] in opps and board[r2][c2] == EMPTY:
                    caps.append(((r,c), (r2,c2), (r1,c1)))
            return caps
        
        def get_all_moves(board, player):
            caps, moves = [], []
            for r in range(8):
                for c in range(8):
                    if board[r][c].lower() == player:
                        p_caps = get_captures(board, r, c)
                        caps.extend(p_caps)
                        if not caps:
                            for dr, dc in get_directions(board[r][c]):
                                r1, c1 = r+dr, c+dc
                                if 0<=r1<8 and 0<=c1<8 and board[r1][c1] == EMPTY:
                                    moves.append(((r,c), (r1,c1), None))
            return caps if caps else moves
        
        def apply_move(board, move):
            nb = copy.deepcopy(board)
            (r1,c1), (r2,c2), mid = move
            nb[r2][c2] = nb[r1][c1]
            nb[r1][c1] = EMPTY
            if mid: nb[mid[0]][mid[1]] = EMPTY
            if nb[r2][c2] == WHITE and r2 == 0: nb[r2][c2] = WHITE_KING
            if nb[r2][c2] == BLACK and r2 == 7: nb[r2][c2] = BLACK_KING
            return nb
        
        def evaluate(board):
            score = 0
            for r in range(8):
                for c in range(8):
                    if board[r][c] == BLACK: score += 10
                    elif board[r][c] == BLACK_KING: score += 20
                    elif board[r][c] == WHITE: score -= 10
                    elif board[r][c] == WHITE_KING: score -= 20
            return score
        
        def minimax(board, depth, alpha, beta, maximizing):
            if depth == 0: return evaluate(board)
            moves = get_all_moves(board, 'b' if maximizing else 'w')
            if not moves: return evaluate(board)
            
            if maximizing:
                val = float('-inf')
                for m in moves:
                    val = max(val, minimax(apply_move(board, m), depth-1, alpha, beta, False))
                    alpha = max(alpha, val)
                    if beta <= alpha: break
                return val
            else:
                val = float('inf')
                for m in moves:
                    val = min(val, minimax(apply_move(board, m), depth-1, alpha, beta, True))
                    beta = min(beta, val)
                    if beta <= alpha: break
                return val
        
        # --- ƏSAS OYUN ---
        
        def main():
            pygame.init()
            win = pygame.display.set_mode((WIDTH, HEIGHT))
            pygame.display.set_caption("Sən vs MehoGPT")
            
            game = GameBoard()
            selected = None
            turn = 'w'
            run = True
        
            while run:
                if turn == 'b': # MehoGPT Növbəsi
                    pygame.time.delay(500)
                    moves = get_all_moves(game.board, 'b')
                    if moves:
                        best_m = None
                        best_s = float('-inf')
                        for m in moves:
                            s = minimax(apply_move(game.board, m), 3, float('-inf'), float('inf'), False)
                            if s > best_s:
                                best_s, best_m = s, m
                        game.board = apply_move(game.board, best_m)
                    turn = 'w'
        
                for event in pygame.event.get():
                    if event.type == pygame.QUIT:
                        run = False
                    
                    if event.type == pygame.MOUSEBUTTONDOWN and turn == 'w':
                        pos = pygame.mouse.get_pos()
                        r, c = pos[1] // SQUARE_SIZE, pos[0] // SQUARE_SIZE
                        
                        if selected:
                            moves = get_all_moves(game.board, 'w')
                            move_done = False
                            for m in moves:
                                if m[0] == selected and m[1] == (r, c):
                                    game.board = apply_move(game.board, m)
                                    move_done = True
                                    if m[2] and get_captures(game.board, r, c): # Çoxlu yemə
                                        selected = (r, c)
                                    else:
                                        turn = 'b'
                                        selected = None
                                    break
                            if not move_done: selected = (r, c) if game.board[r][c].lower() == 'w' else None
                        else:
                            if game.board[r][c].lower() == 'w':
                                selected = (r, c)
        
                game.draw(win, selected)
                pygame.display.update()
        
            pygame.quit()
        
        if __name__ == "__main__":
            main()
    elif "sözün düzgün yazılışını göstər" in sual:
        print("MehoGPT: təbikidə hansı sözü istəyirsən?")
        söz = input("Söz: ")
        url = "https://orfoqrafiya.azleks.az/aze/" + söz.replace(" ", "+")
        webbrowser.open(url)
        print("MehoGPT: Axtarış açıldı")
    elif "çox sağ ol" in sual:
        print("MehoGPT: Dəyməz")
    elif "youtube da axtarış et" in sual:
        print("MehoGPT: Nə axtarmaq istəyirsiniz")
        axtar = input("Axtarmaq istədiyinizi yazın: ")
        url = "https://www.youtube.com/results?search_query=" + axtar.replace(" ", "+")
        webbrowser.open(url)
        print("MehoGPT: Axtarış açıldı")
    elif "bir şey axtar" in sual:
        print("MehoGPT: Nə axtarmaq istəyirsiniz")
        axtar = input("Axtarmaq istədiynizi yazın: ")
        url = "https://az.wikipedia.org/wiki/" + axtar
        webbrowser.open(url)
        print("MehoGPT: Axtarış açıldı")
    elif "google da axtarış et" in sual:
        print("MehoGPT: nə axtarmaq istəyirsiniz?")
        axtar = input("Axtarmaq istədiyinizi yazın: ")
        url = "https://www.google.com/search?q=" + axtar.replace(" ", "+")
        webbrowser.open(url)
        print("Axtarış açıldı!")
    elif "link gönder" in sual:
         print("MehoGPT: saytın adını yaz")
         deneme = input("sayt adı: ")
         a = "https://" + deneme + ".com"
         print("Link:", a)
    elif "dediklərimi təkrarla" in sual:
        print("MehoGPT: Yaxşı")
        təkrar = input("təkrar: ")
        print("MehoGPT: " + təkrar)
    elif "8 mart" in sual:
            mesaj = "8 MART BEYNƏLXALQ QADINLAR GÜNÜNÜZ MÜBARƏK OLSUN!" 
            print("MehoGPT: " + mesaj)
    elif "kalkulyator" in sual:
        print("MehoGPT: Zəhmət olmasa seçin (hesaplama, qüvvət üstü vurma, kök altı")
        seçim = (input("Seçim: "))
        if "hesaplama" in seçim:
            print("MehoGPT: Zəhmət olmasa seçin (toplama, çıxma, vurma, bölmə)")
            əməliyyat = (input("Seçim: "))
            a = (int(input("Rəqəm1: ")))
            b = (int(input("Rəqəm2: ")))
            if əməliyyat == "toplama":
                print("MehoGPT: Nəticə: ", a + b)
            elif əməliyyat == "çıxma":
                  print("MehoGPT: Nəticə: ", a - b)
            elif əməliyyat == "vurma":
                  print("MehoGPT: Nəticə: ", a * b)
            elif əməliyyat == "bölmə":
                  print("MehoGPT: Nəticə: ", a / b)
            else: 
                print("MehoGPT: Elə seçenek yoxdu")
        elif "qüvvət üstü vurma" in seçim:
            print("MehoGPT: Zəhmət olmasa  rəqəmləri deyin")
            a = (int(input("Rəqəm: ")))
            b = (int(input("qüvvət: ")))
            c = a ** b
            print("MehoGPT: ", c)
        elif "kök altı" in seçim:
            print("MehoGPT: Zəhmət olmasa rəqəmi deyin") 
            rəqəm = (int(input("Rəqəm: ")))
            if rəqəm < 0:
                print("MehoGPT: Mənfi ədədin kökü yoxdur") 
            else:
                nəticə = math.sqrt(rəqəm)
                print("MehoGPT: Nəticə: ", nəticə)
        else:
            print("MehoGPT: Elə seçenek yoxdu") 
    elif "mahnı oxut" in sual or "musiqi oxut" in sual:
        print("MehoGPT: Hansı mahnını oxudum?")
        mahni = input("Mahnı: ")
        axtaris_url = "https://www.youtube.com/results?search_query=" + urllib.parse.quote(mahni)
        request = urllib.request.Request(axtaris_url, headers={"User-Agent": "Mozilla/5.0"})
        sehife = urllib.request.urlopen(request).read().decode()
        tapilanlar = re.findall(r"watch\?v=(\S{11})", sehife)
        if tapilanlar:
            video_id = tapilanlar[0]
            link = "https://www.youtube.com/watch?v=" + video_id
            print("MehoGPT: Mahnı tapıldı, açılır")
            webbrowser.open(link)
        else:
            print("MehoGPT: Təəssüf ki, bu mahnını tapa bilmədim")
    elif "sənin ad günün nə vaxtdır?" in sual:
        print("MehoGPT: 15 12 2025-ci il yəni 15 dekabr 2025")
    elif "ad gününü təbrik edirəm" in sual:
        print("MehoGPT: Çox sağ ol")
    else:
        tapildi_yaddasda = False
        for yaddas_sual, yaddas_cavab in yaddas.items():
            if yaddas_sual in sual:
                print("MehoGPT: " + yaddas_cavab)
                tapildi_yaddasda = True
                break
            
        if not tapildi_yaddasda:
            print("MehoGPT: Üzr istəyirəm, bunu başa düşmədim. Mənə öyrədə bilərsən?")
            yeni_cavab = input("Sən (düzgün cavabı yaz, keçmək üçün Enter bas): ")
            if yeni_cavab.strip() != "":
                yaddasa_elave_et(sual, yeni_cavab)
                yaddas[sual] = yeni_cavab
                print("MehoGPT: Təşəkkürlər! Bunu artıq öyrəndim, bir də soruşsan bilirəm. ✅")