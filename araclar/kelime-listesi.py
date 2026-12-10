# -*- coding: utf-8 -*-
# Yunanca başlangıç kelime listesi (A1–A2) -> kelimeler.json
# Satır biçimi: kelime | okunuş | anlam | tür | örnek | örnek (tr) | eş anlam ; | zıt anlam ;
import json, re, sys
sys.stdout.reconfigure(encoding="utf-8")

DECKS = [
("A1", "Selamlaşma", """
γεια σου | yia su | merhaba, hoşça kal | ünl. | Γεια σου, Μαρία! | Merhaba Maria! | αντίο |
καλημέρα | kaliméra | günaydın | ünl. | Καλημέρα, τι κάνεις; | Günaydın, nasılsın? | | καληνύχτα
καλησπέρα | kalispéra | iyi akşamlar | ünl. | Καλησπέρα σε όλους. | Herkese iyi akşamlar. | |
καληνύχτα | kaliníhta | iyi geceler | ünl. | Καληνύχτα, τα λέμε αύριο. | İyi geceler, yarın görüşürüz. | | καλημέρα
ευχαριστώ | efharistó | teşekkür ederim | f. | Ευχαριστώ πολύ για τη βοήθεια. | Yardım için çok teşekkür ederim. | |
παρακαλώ | parakaló | lütfen, rica ederim | zf. | Ένα νερό, παρακαλώ. | Bir su, lütfen. | |
ναι | ne | evet | zf. | Ναι, είμαι έτοιμος. | Evet, hazırım. | | όχι
όχι | óhi | hayır | zf. | Όχι, δεν θέλω καφέ. | Hayır, kahve istemiyorum. | | ναι
συγγνώμη | signómi | özür dilerim, affedersiniz | ünl. | Συγγνώμη, πού είναι ο σταθμός; | Affedersiniz, istasyon nerede? | |
αντίο | adío | hoşça kal, güle güle | ünl. | Αντίο, καλό ταξίδι! | Hoşça kal, iyi yolculuklar! | γεια σου |
χαίρω πολύ | héro polí | memnun oldum | ünl. | Χαίρω πολύ, με λένε Νίκο. | Memnun oldum, adım Nikos. | |
τι κάνεις | ti kánis | nasılsın | ünl. | Γεια, τι κάνεις σήμερα; | Selam, bugün nasılsın? | |
καλά | kalá | iyi | zf. | Είμαι καλά, ευχαριστώ. | İyiyim, teşekkürler. | |
εντάξει | endáksi | tamam | zf. | Εντάξει, πάμε μαζί. | Tamam, birlikte gidelim. | |
καλωσόρισες | kalosórises | hoş geldin | ünl. | Καλωσόρισες στην Ελλάδα! | Yunanistan'a hoş geldin! | |
"""),
("A1", "Zamirler ve Olmak", """
εγώ | egó | ben | zm. | Εγώ είμαι από την Τουρκία. | Ben Türkiye'denim. | |
εσύ | esí | sen | zm. | Εσύ πού μένεις; | Sen nerede oturuyorsun? | |
αυτός | aftós | o (erkek) | zm. | Αυτός είναι ο αδελφός μου. | O benim erkek kardeşim. | |
αυτή | aftí | o (kadın) | zm. | Αυτή είναι δασκάλα. | O bir öğretmen. | |
εμείς | emís | biz | zm. | Εμείς πάμε σινεμά. | Biz sinemaya gidiyoruz. | |
εσείς | esís | siz | zm. | Εσείς είστε από εδώ; | Siz buralı mısınız? | |
αυτοί | aftí | onlar | zm. | Αυτοί είναι φίλοι μου. | Onlar benim arkadaşlarım. | |
είμαι | íme | olmak (ben), -im | f. | Είμαι φοιτητής. | Öğrenciyim. | |
είσαι | íse | olmak (sen), -sin | f. | Είσαι κουρασμένος; | Yorgun musun? | |
είναι | íne | olmak (o ya da onlar), -dir | f. | Ο καιρός είναι ωραίος. | Hava güzel. | |
είμαστε | ímaste | olmak (biz), -iz | f. | Είμαστε στο σπίτι. | Evdeyiz. | |
έχω | ého | sahip olmak, -im var | f. | Έχω δύο αδέλφια. | İki kardeşim var. | |
θέλω | thélo | istemek | f. | Θέλω έναν καφέ. | Bir kahve istiyorum. | |
με λένε | me léne | adım | f. | Με λένε Αλί. | Adım Ali. | |
μου | mu | benim | zm. | Το σπίτι μου είναι μικρό. | Evim küçük. | |
"""),
("A1", "Sayılar", """
ένα | éna | bir | s. | Έχω ένα σπίτι στο νησί. | Adada bir evim var. | |
δύο | dío | iki | s. | Θέλω δύο εισιτήρια. | İki bilet istiyorum. | |
τρία | tría | üç | s. | Έχουμε τρία παιδιά. | Üç çocuğumuz var. | |
τέσσερα | tésera | dört | s. | Το τραπέζι έχει τέσσερα πόδια. | Masanın dört ayağı var. | |
πέντε | pénde | beş | s. | Η ώρα είναι πέντε. | Saat beş. | |
έξι | éksi | altı | s. | Ξυπνάω στις έξι. | Altıda uyanıyorum. | |
επτά | eptá | yedi | s. | Η εβδομάδα έχει επτά μέρες. | Haftada yedi gün var. | |
οκτώ | októ | sekiz | s. | Το μάθημα αρχίζει στις οκτώ. | Ders sekizde başlıyor. | |
εννέα | enéa | dokuz | s. | Ο γιος μου είναι εννέα χρονών. | Oğlum dokuz yaşında. | |
δέκα | déka | on | s. | Περιμένω δέκα λεπτά. | On dakika bekliyorum. | |
είκοσι | íkosi | yirmi | s. | Είμαι είκοσι χρονών. | Yirmi yaşındayım. | |
εκατό | ekató | yüz | s. | Το βιβλίο έχει εκατό σελίδες. | Kitap yüz sayfa. | |
μηδέν | midén | sıfır | s. | Ο αριθμός είναι μηδέν. | Sayı sıfır. | |
πρώτος | prótos | birinci, ilk | s. | Ο πρώτος μαθητής είναι ο Γιάννης. | İlk öğrenci Yannis. | | τελευταίος
πόσο | póso | ne kadar | zf. | Πόσο κάνει αυτό; | Bu ne kadar? | |
"""),
("A1", "Aile", """
η μητέρα | i mitéra | anne | i. | Η μητέρα μου μαγειρεύει. | Annem yemek pişiriyor. | η μαμά | ο πατέρας
ο πατέρας | o patéras | baba | i. | Ο πατέρας μου δουλεύει πολύ. | Babam çok çalışıyor. | ο μπαμπάς | η μητέρα
ο αδελφός | o adelfós | erkek kardeş | i. | Ο αδελφός μου είναι ψηλός. | Erkek kardeşim uzun boylu. | | η αδελφή
η αδελφή | i adelfí | kız kardeş | i. | Η αδελφή μου σπουδάζει. | Kız kardeşim üniversitede okuyor. | | ο αδελφός
ο γιος | o yos | oğul | i. | Ο γιος μας παίζει έξω. | Oğlumuz dışarıda oynuyor. | | η κόρη
η κόρη | i kóri | kız evlat | i. | Η κόρη τους είναι γιατρός. | Kızları doktor. | | ο γιος
το παιδί | to pedí | çocuk | i. | Το παιδί κοιμάται. | Çocuk uyuyor. | |
η οικογένεια | i ikoyénia | aile | i. | Η οικογένεια είναι το πιο σημαντικό. | Aile en önemli şeydir. | |
ο παππούς | o papús | dede | i. | Ο παππούς μου είναι ογδόντα χρονών. | Dedem seksen yaşında. | | η γιαγιά
η γιαγιά | i yayá | nine, babaanne, anneanne | i. | Η γιαγιά φτιάχνει γλυκά. | Nine tatlı yapıyor. | | ο παππούς
ο άντρας | o ándras | adam, koca | i. | Ο άντρας της είναι Έλληνας. | Kocası Yunanlı. | | η γυναίκα
η γυναίκα | i yinéka | kadın, eş | i. | Η γυναίκα διαβάζει εφημερίδα. | Kadın gazete okuyor. | | ο άντρας
ο φίλος | o fílos | arkadaş | i. | Ο φίλος μου μένει στην Αθήνα. | Arkadaşım Atina'da oturuyor. | | ο εχθρός
ο θείος | o thíos | amca, dayı | i. | Ο θείος μου έχει ένα μαγαζί. | Amcamın bir dükkânı var. | | η θεία
η θεία | i thía | teyze, hala | i. | Η θεία μου ζει στη Θεσσαλονίκη. | Teyzem Selanik'te yaşıyor. | | ο θείος
"""),
("A1", "Ev", """
το σπίτι | to spíti | ev | i. | Το σπίτι μας έχει κήπο. | Evimizin bahçesi var. | |
το δωμάτιο | to domátio | oda | i. | Το δωμάτιο είναι φωτεινό. | Oda aydınlık. | |
η κουζίνα | i kuzína | mutfak | i. | Η κουζίνα είναι καθαρή. | Mutfak temiz. | |
το μπάνιο | to bánio | banyo | i. | Το μπάνιο είναι δίπλα. | Banyo yanda. | |
το κρεβάτι | to kreváti | yatak | i. | Το κρεβάτι είναι άνετο. | Yatak rahat. | |
το τραπέζι | to trapézi | masa | i. | Το τραπέζι είναι από ξύλο. | Masa tahtadan. | |
η καρέκλα | i karékla | sandalye | i. | Η καρέκλα είναι σπασμένη. | Sandalye kırık. | |
η πόρτα | i pórta | kapı | i. | Η πόρτα είναι ανοιχτή. | Kapı açık. | |
το παράθυρο | to paráthiro | pencere | i. | Το παράθυρο βλέπει στη θάλασσα. | Pencere denize bakıyor. | |
το κλειδί | to klidí | anahtar | i. | Το κλειδί είναι στο τραπέζι. | Anahtar masada. | |
ο κήπος | o kípos | bahçe | i. | Ο κήπος έχει πολλά λουλούδια. | Bahçede çok çiçek var. | |
η τηλεόραση | i tileórasi | televizyon | i. | Η τηλεόραση είναι καινούργια. | Televizyon yeni. | |
το ψυγείο | to psiyío | buzdolabı | i. | Το ψυγείο είναι άδειο. | Buzdolabı boş. | |
ο καναπές | o kanapés | kanepe | i. | Ο καναπές είναι μπλε. | Kanepe mavi. | |
η σκάλα | i skála | merdiven | i. | Η σκάλα είναι στενή. | Merdiven dar. | |
"""),
("A1", "Yiyecek ve İçecek", """
το ψωμί | to psomí | ekmek | i. | Το ψωμί είναι φρέσκο. | Ekmek taze. | |
το νερό | to neró | su | i. | Το νερό είναι κρύο. | Su soğuk. | |
ο καφές | o kafés | kahve | i. | Ο καφές είναι πολύ ζεστός. | Kahve çok sıcak. | |
το τσάι | to tsái | çay | i. | Το τσάι με λεμόνι είναι ωραίο. | Limonlu çay güzel. | |
το γάλα | to gála | süt | i. | Το γάλα είναι στο ψυγείο. | Süt buzdolabında. | |
το τυρί | to tirí | peynir | i. | Το τυρί φέτα είναι ελληνικό. | Feta peyniri Yunan'dır. | |
το κρασί | to krasí | şarap | i. | Το κρασί είναι κόκκινο. | Şarap kırmızı. | |
το κρέας | to kréas | et | i. | Το κρέας είναι νόστιμο. | Et lezzetli. | |
το ψάρι | to psári | balık | i. | Το ψάρι είναι φρέσκο σήμερα. | Balık bugün taze. | |
το αυγό | to avgó | yumurta | i. | Το αυγό είναι βραστό. | Yumurta haşlanmış. | |
η σαλάτα | i saláta | salata | i. | Η σαλάτα έχει ντομάτα. | Salatada domates var. | |
το μήλο | to mílo | elma | i. | Το μήλο είναι κόκκινο. | Elma kırmızı. | |
η ντομάτα | i domáta | domates | i. | Η ντομάτα είναι ώριμη. | Domates olgun. | |
η ζάχαρη | i záhari | şeker | i. | Η ζάχαρη είναι στο ντουλάπι. | Şeker dolapta. | |
το φαγητό | to fayitó | yemek | i. | Το φαγητό είναι έτοιμο. | Yemek hazır. | |
"""),
("A1", "Temel Fiiller 1", """
κάνω | káno | yapmak | f. | Κάνω γυμναστική κάθε μέρα. | Her gün spor yapıyorum. | |
πάω | páo | gitmek | f. | Πάω στη δουλειά με το λεωφορείο. | İşe otobüsle gidiyorum. | πηγαίνω | έρχομαι
τρώω | tróo | yemek yemek | f. | Τρώω πρωινό στις επτά. | Yedide kahvaltı ediyorum. | |
πίνω | píno | içmek | f. | Πίνω πολύ νερό. | Çok su içiyorum. | |
μιλάω | miláo | konuşmak | f. | Μιλάω λίγα ελληνικά. | Biraz Yunanca konuşuyorum. | |
διαβάζω | diavázo | okumak, ders çalışmak | f. | Διαβάζω ένα βιβλίο. | Bir kitap okuyorum. | |
γράφω | gráfo | yazmak | f. | Γράφω ένα γράμμα. | Bir mektup yazıyorum. | |
βλέπω | vlépo | görmek, izlemek | f. | Βλέπω τηλεόραση το βράδυ. | Akşam televizyon izliyorum. | |
ακούω | akúo | duymak, dinlemek | f. | Ακούω μουσική. | Müzik dinliyorum. | |
μένω | méno | oturmak, kalmak | f. | Μένω στην Κωνσταντινούπολη. | İstanbul'da oturuyorum. | |
δουλεύω | dulévo | çalışmak | f. | Δουλεύω σε ένα γραφείο. | Bir ofiste çalışıyorum. | |
ξέρω | kséro | bilmek | f. | Ξέρω τον δρόμο. | Yolu biliyorum. | |
αγαπώ | agapó | sevmek | f. | Αγαπώ την οικογένειά μου. | Ailemi seviyorum. | | μισώ
μαθαίνω | mathéno | öğrenmek | f. | Μαθαίνω ελληνικά. | Yunanca öğreniyorum. | |
κοιμάμαι | kimáme | uyumak | f. | Κοιμάμαι στις έντεκα. | On birde uyuyorum. | | ξυπνάω
"""),
("A1", "Temel Fiiller 2", """
έρχομαι | érhome | gelmek | f. | Έρχομαι αμέσως. | Hemen geliyorum. | | φεύγω
φεύγω | févgo | ayrılmak, gitmek | f. | Φεύγω αύριο το πρωί. | Yarın sabah gidiyorum. | | έρχομαι
αγοράζω | agorázo | satın almak | f. | Αγοράζω ψωμί από τον φούρνο. | Fırından ekmek alıyorum. | | πουλάω
πληρώνω | pliróno | ödemek | f. | Πληρώνω με κάρτα. | Kartla ödüyorum. | |
ανοίγω | aníyo | açmak | f. | Ανοίγω το παράθυρο. | Pencereyi açıyorum. | | κλείνω
κλείνω | klíno | kapatmak | f. | Κλείνω την πόρτα. | Kapıyı kapatıyorum. | | ανοίγω
παίζω | pézo | oynamak | f. | Παίζω ποδόσφαιρο. | Futbol oynuyorum. | |
περιμένω | periméno | beklemek | f. | Περιμένω το λεωφορείο. | Otobüsü bekliyorum. | |
ψάχνω | psáhno | aramak | f. | Ψάχνω τα κλειδιά μου. | Anahtarlarımı arıyorum. | |
βοηθάω | voitháo | yardım etmek | f. | Βοηθάω τη μητέρα μου. | Anneme yardım ediyorum. | |
καταλαβαίνω | katalavéno | anlamak | f. | Δεν καταλαβαίνω την ερώτηση. | Soruyu anlamıyorum. | |
μπορώ | boró | -ebilmek | f. | Μπορώ να σε βοηθήσω; | Sana yardım edebilir miyim? | |
πρέπει | prépi | gerekmek, -meli | f. | Πρέπει να φύγω τώρα. | Şimdi gitmeliyim. | |
λέω | léo | söylemek, demek | f. | Λέω την αλήθεια. | Doğruyu söylüyorum. | |
παίρνω | pérno | almak | f. | Παίρνω ταξί για το αεροδρόμιο. | Havalimanına taksiyle gidiyorum. | | δίνω
"""),
("A1", "Zaman", """
σήμερα | símera | bugün | zf. | Σήμερα έχει ήλιο. | Bugün güneşli. | |
αύριο | ávrio | yarın | zf. | Αύριο πάμε στη θάλασσα. | Yarın denize gidiyoruz. | | χθες
χθες | hthes | dün | zf. | Χθες ήμουν άρρωστος. | Dün hastaydım. | | αύριο
τώρα | tóra | şimdi | zf. | Τώρα τρώω. | Şimdi yemek yiyorum. | |
πάντα | pánda | her zaman | zf. | Πάντα πίνω καφέ το πρωί. | Sabahları her zaman kahve içerim. | | ποτέ
ποτέ | poté | asla, hiç | zf. | Δεν τρώω ποτέ κρέας. | Asla et yemem. | | πάντα
μετά | metá | sonra | zf. | Τα λέμε μετά. | Sonra görüşürüz. | | πριν
πριν | prin | önce | zf. | Πλένω τα χέρια πριν από το φαγητό. | Yemekten önce ellerimi yıkıyorum. | | μετά
το πρωί | to proí | sabah | i. | Το πρωί πηγαίνω για τρέξιμο. | Sabah koşuya gidiyorum. | | το βράδυ
το βράδυ | to vrádi | akşam | i. | Το βράδυ διαβάζω. | Akşam ders çalışıyorum. | | το πρωί
η μέρα | i méra | gün | i. | Η μέρα είναι μεγάλη το καλοκαίρι. | Yazın gün uzun. | | η νύχτα
η εβδομάδα | i evdomáda | hafta | i. | Η εβδομάδα περνάει γρήγορα. | Hafta hızlı geçiyor. | |
ο μήνας | o mínas | ay (takvim) | i. | Ο μήνας έχει τριάντα μέρες. | Ayda otuz gün var. | |
ο χρόνος | o hrónos | yıl, zaman | i. | Ο χρόνος περνάει γρήγορα. | Zaman hızlı geçiyor. | |
η ώρα | i óra | saat | i. | Η ώρα είναι τρεις. | Saat üç. | |
"""),
("A1", "Sıfatlar", """
μεγάλος | megálos | büyük | s. | Ο σκύλος είναι μεγάλος. | Köpek büyük. | | μικρός
μικρός | mikrós | küçük | s. | Ο κήπος είναι μικρός. | Bahçe küçük. | | μεγάλος
καλός | kalós | iyi | s. | Είναι καλός άνθρωπος. | O iyi bir insan. | | κακός
κακός | kakós | kötü | s. | Ο καιρός είναι κακός σήμερα. | Hava bugün kötü. | | καλός
καινούργιος | kenúryos | yeni | s. | Ο υπολογιστής είναι καινούργιος. | Bilgisayar yeni. | νέος | παλιός
παλιός | paliós | eski | s. | Ο δρόμος είναι παλιός. | Yol eski. | | καινούργιος
ζεστός | zestós | sıcak | s. | Ο καφές είναι ζεστός. | Kahve sıcak. | | κρύος
κρύος | kríos | soğuk | s. | Ο καιρός είναι κρύος. | Hava soğuk. | | ζεστός
ωραίος | oréos | güzel, hoş | s. | Ο καιρός είναι ωραίος. | Hava güzel. | όμορφος | άσχημος
όμορφος | ómorfos | güzel, yakışıklı | s. | Ο κήπος είναι όμορφος. | Bahçe güzel. | ωραίος | άσχημος
ψηλός | psilós | uzun boylu, yüksek | s. | Ο αδελφός μου είναι ψηλός. | Erkek kardeşim uzun boylu. | | κοντός
κοντός | kondós | kısa | s. | Ο δρόμος είναι κοντός. | Yol kısa. | | ψηλός
γρήγορος | grígoros | hızlı | s. | Ο σκύλος είναι γρήγορος. | Köpek hızlı. | | αργός
αργός | argós | yavaş | s. | Ο υπολογιστής είναι αργός. | Bilgisayar yavaş. | | γρήγορος
εύκολος | éfkolos | kolay | s. | Ο δρόμος είναι εύκολος. | Yol kolay. | | δύσκολος
"""),
("A1", "Renkler ve Durumlar", """
άσπρος | áspros | beyaz | s. | Ο τοίχος είναι άσπρος. | Duvar beyaz. | λευκός | μαύρος
μαύρος | mávros | siyah | s. | Ο σκύλος μου είναι μαύρος. | Köpeğim siyah. | | άσπρος
κόκκινος | kókinos | kırmızı | s. | Ο φάκελος είναι κόκκινος. | Zarf kırmızı. | |
πράσινος | prásinos | yeşil | s. | Ο κήπος είναι πράσινος. | Bahçe yeşil. | |
μπλε | ble | mavi | s. | Ο ουρανός είναι μπλε. | Gökyüzü mavi. | |
κίτρινος | kítrinos | sarı | s. | Ο ήλιος είναι κίτρινος. | Güneş sarı. | |
δύσκολος | dískolos | zor | s. | Ο στόχος είναι δύσκολος. | Hedef zor. | | εύκολος
ακριβός | akrivós | pahalı | s. | Ο καφές εδώ είναι ακριβός. | Burada kahve pahalı. | | φτηνός
φτηνός | ftinós | ucuz | s. | Ο καφές εκεί είναι φτηνός. | Orada kahve ucuz. | | ακριβός
χαρούμενος | harúmenos | mutlu, neşeli | s. | Ο Νίκος είναι χαρούμενος σήμερα. | Nikos bugün mutlu. | ευτυχισμένος | λυπημένος
λυπημένος | lipiménos | üzgün | s. | Γιατί είσαι λυπημένος; | Neden üzgünsün? | | χαρούμενος
κουρασμένος | kurazménos | yorgun | s. | Είμαι πολύ κουρασμένος. | Çok yorgunum. | | ξεκούραστος
άδειος | ádios | boş | s. | Ο δρόμος είναι άδειος. | Yol boş. | | γεμάτος
γεμάτος | yemátos | dolu | s. | Ο κήπος είναι γεμάτος λουλούδια. | Bahçe çiçeklerle dolu. | | άδειος
νόστιμος | nóstimos | lezzetli | s. | Ο μουσακάς είναι νόστιμος. | Musakka lezzetli. | |
"""),
("A1", "Şehir", """
η πόλη | i póli | şehir | i. | Η πόλη είναι γεμάτη κόσμο. | Şehir insanla dolu. | | το χωριό
ο δρόμος | o drómos | yol, sokak | i. | Ο δρόμος είναι στενός. | Sokak dar. | |
το σχολείο | to sholío | okul | i. | Το σχολείο είναι κοντά. | Okul yakın. | |
το νοσοκομείο | to nosokomío | hastane | i. | Το νοσοκομείο είναι στο κέντρο. | Hastane merkezde. | |
η τράπεζα | i trápeza | banka | i. | Η τράπεζα ανοίγει στις οκτώ. | Banka sekizde açılıyor. | |
το φαρμακείο | to farmakío | eczane | i. | Το φαρμακείο είναι απέναντι. | Eczane karşıda. | |
το εστιατόριο | to estiatório | restoran | i. | Το εστιατόριο είναι γεμάτο. | Restoran dolu. | |
το μαγαζί | to magazí | dükkân | i. | Το μαγαζί κλείνει στις εννέα. | Dükkân dokuzda kapanıyor. | |
η αγορά | i agorá | çarşı, pazar | i. | Η αγορά έχει φρέσκα φρούτα. | Pazarda taze meyve var. | |
η εκκλησία | i eklisía | kilise | i. | Η εκκλησία είναι πολύ παλιά. | Kilise çok eski. | |
η πλατεία | i platía | meydan | i. | Η πλατεία είναι στο κέντρο. | Meydan merkezde. | |
το λεωφορείο | to leoforío | otobüs | i. | Το λεωφορείο έρχεται σε πέντε λεπτά. | Otobüs beş dakikaya geliyor. | |
ο σταθμός | o stathmós | istasyon | i. | Ο σταθμός είναι μακριά. | İstasyon uzak. | |
το αεροδρόμιο | to aerodrómio | havalimanı | i. | Το αεροδρόμιο είναι έξω από την πόλη. | Havalimanı şehrin dışında. | |
το ξενοδοχείο | to ksenodohío | otel | i. | Το ξενοδοχείο έχει πισίνα. | Otelin havuzu var. | |
"""),
("A1", "Soru Kelimeleri ve Bağlaçlar", """
τι | ti | ne | zm. | Τι θέλεις; | Ne istiyorsun? | |
πού | pu | nerede, nereye | zf. | Πού είναι η τουαλέτα; | Tuvalet nerede? | |
πότε | póte | ne zaman | zf. | Πότε φεύγει το τρένο; | Tren ne zaman kalkıyor? | |
γιατί | yatí | neden, çünkü | zf. | Γιατί άργησες; | Neden geciktin? | |
πώς | pos | nasıl | zf. | Πώς πάμε στο κέντρο; | Merkeze nasıl gideriz? | |
ποιος | pios | kim, hangi | zm. | Ποιος είναι αυτός; | O kim? | |
πόσος | pósos | ne kadar, kaç | zm. | Πόσος καιρός χρειάζεται; | Ne kadar zaman gerekiyor? | |
και | ke | ve | bağ. | Ψωμί και τυρί, παρακαλώ. | Ekmek ve peynir, lütfen. | |
αλλά | alá | ama, fakat | bağ. | Θέλω, αλλά δεν μπορώ. | İstiyorum ama yapamam. | |
ή | i | veya, ya da | bağ. | Καφέ ή τσάι; | Kahve mi, çay mı? | |
επειδή | epidí | çünkü | bağ. | Μένω σπίτι επειδή βρέχει. | Yağmur yağdığı için evde kalıyorum. | |
αν | an | eğer | bağ. | Αν θέλεις, έλα μαζί μας. | İstersen bizimle gel. | |
με | me | ile | ed. | Πάω με το αυτοκίνητο. | Arabayla gidiyorum. | | χωρίς
χωρίς | horís | olmadan, -siz | ed. | Πίνω καφέ χωρίς ζάχαρη. | Kahveyi şekersiz içiyorum. | | με
για | ya | için | ed. | Αυτό είναι για σένα. | Bu senin için. | |
"""),
("A1", "Yer ve Yön", """
εδώ | edó | burada, buraya | zf. | Έλα εδώ! | Buraya gel! | | εκεί
εκεί | ekí | orada | zf. | Το βιβλίο είναι εκεί. | Kitap orada. | | εδώ
κοντά | kondá | yakın, yakında | zf. | Το σπίτι μου είναι κοντά. | Evim yakın. | | μακριά
μακριά | makriá | uzak, uzakta | zf. | Η θάλασσα είναι μακριά. | Deniz uzak. | | κοντά
δεξιά | deksiá | sağda, sağa | zf. | Η τράπεζα είναι δεξιά. | Banka sağda. | | αριστερά
αριστερά | aristerá | solda, sola | zf. | Στρίψε αριστερά. | Sola dön. | | δεξιά
ευθεία | efthía | düz, dosdoğru | zf. | Πήγαινε ευθεία. | Düz git. | |
πάνω | páno | yukarıda, üstte | zf. | Το κλειδί είναι πάνω στο τραπέζι. | Anahtar masanın üstünde. | | κάτω
κάτω | káto | aşağıda, altta | zf. | Η γάτα είναι κάτω από το κρεβάτι. | Kedi yatağın altında. | | πάνω
μέσα | mésa | içeride, içinde | zf. | Τα κλειδιά είναι μέσα στην τσάντα. | Anahtarlar çantanın içinde. | | έξω
έξω | ékso | dışarıda | zf. | Τα παιδιά παίζουν έξω. | Çocuklar dışarıda oynuyor. | | μέσα
δίπλα | dípla | yanında | zf. | Η τράπεζα είναι δίπλα στο φαρμακείο. | Banka eczanenin yanında. | |
απέναντι | apénandi | karşısında | zf. | Το σχολείο είναι απέναντι. | Okul karşıda. | |
μπροστά | brostá | önde, önünde | zf. | Περιμένω μπροστά στο σινεμά. | Sinemanın önünde bekliyorum. | | πίσω
πίσω | píso | arkada, arkasında | zf. | Ο κήπος είναι πίσω από το σπίτι. | Bahçe evin arkasında. | | μπροστά
"""),
("A2", "Doğa ve Hava", """
η θάλασσα | i thálasa | deniz | i. | Η θάλασσα είναι ζεστή. | Deniz sıcak. | |
ο ήλιος | o ílios | güneş | i. | Ο ήλιος λάμπει. | Güneş parlıyor. | |
η βροχή | i vrohí | yağmur | i. | Η βροχή σταματάει. | Yağmur duruyor. | |
ο καιρός | o kerós | hava (durumu) | i. | Ο καιρός αλλάζει γρήγορα. | Hava hızlı değişiyor. | |
ο ουρανός | o uranós | gökyüzü | i. | Ο ουρανός είναι καθαρός. | Gökyüzü açık. | |
το βουνό | to vunó | dağ | i. | Το βουνό είναι ψηλό. | Dağ yüksek. | |
το νησί | to nisí | ada | i. | Το νησί είναι μικρό. | Ada küçük. | |
το δέντρο | to déndro | ağaç | i. | Το δέντρο είναι ψηλό. | Ağaç uzun. | |
το λουλούδι | to lulúdi | çiçek | i. | Το λουλούδι μυρίζει ωραία. | Çiçek güzel kokuyor. | |
ο άνεμος | o ánemos | rüzgâr | i. | Ο άνεμος είναι δυνατός. | Rüzgâr güçlü. | αέρας |
το χιόνι | to hióni | kar | i. | Το χιόνι είναι άσπρο. | Kar beyaz. | |
η παραλία | i paralía | plaj, sahil | i. | Η παραλία έχει άμμο. | Plajda kum var. | |
το καλοκαίρι | to kalokéri | yaz | i. | Το καλοκαίρι πάμε διακοπές. | Yazın tatile gidiyoruz. | | ο χειμώνας
ο χειμώνας | o himónas | kış | i. | Ο χειμώνας είναι κρύος. | Kış soğuk. | | το καλοκαίρι
η άνοιξη | i ániksi | ilkbahar | i. | Η άνοιξη είναι η αγαπημένη μου εποχή. | İlkbahar en sevdiğim mevsim. | | το φθινόπωρο
"""),
("A2", "Vücut ve Sağlık", """
το κεφάλι | to kefáli | baş, kafa | i. | Το κεφάλι μου πονάει. | Başım ağrıyor. | |
το χέρι | to héri | el, kol | i. | Το χέρι μου είναι κρύο. | Elim soğuk. | |
το πόδι | to pódi | ayak, bacak | i. | Το πόδι του είναι σπασμένο. | Ayağı kırık. | |
το μάτι | to máti | göz | i. | Το μάτι μου είναι κόκκινο. | Gözüm kızarık. | |
το στόμα | to stóma | ağız | i. | Το στόμα του μωρού είναι μικρό. | Bebeğin ağzı küçük. | |
η καρδιά | i kardiá | kalp | i. | Η καρδιά χτυπάει γρήγορα. | Kalp hızlı atıyor. | |
ο γιατρός | o yatrós | doktor | i. | Ο γιατρός είναι στο νοσοκομείο. | Doktor hastanede. | |
το φάρμακο | to fármako | ilaç | i. | Το φάρμακο είναι πικρό. | İlaç acı. | |
ο πόνος | o pónos | ağrı | i. | Ο πόνος περνάει. | Ağrı geçiyor. | |
άρρωστος | árostos | hasta | s. | Ο Γιώργος είναι άρρωστος. | Yorgos hasta. | | υγιής
υγιής | iyiís | sağlıklı | s. | Ο παππούς είναι υγιής. | Dede sağlıklı. | | άρρωστος
πονάω | ponáo | ağrımak, acımak | f. | Πονάω πολύ. | Çok ağrım var. | |
ο πυρετός | o piretós | ateş (hastalık) | i. | Ο πυρετός ανεβαίνει. | Ateş yükseliyor. | |
το δόντι | to dóndi | diş | i. | Το δόντι μου πονάει. | Dişim ağrıyor. | |
η υγεία | i iyía | sağlık | i. | Η υγεία είναι το πιο σημαντικό. | Sağlık en önemli şeydir. | |
"""),
("A2", "Alışveriş ve Para", """
τα λεφτά | ta leftá | para | i. | Τα λεφτά δεν φτάνουν. | Para yetmiyor. | τα χρήματα |
η τιμή | i timí | fiyat | i. | Η τιμή είναι καλή. | Fiyat iyi. | |
ο λογαριασμός | o logariazmós | hesap | i. | Ο λογαριασμός, παρακαλώ. | Hesap, lütfen. | |
η απόδειξη | i apódiksi | fiş, makbuz | i. | Η απόδειξη είναι μέσα στην τσάντα. | Fiş çantanın içinde. | |
η τσάντα | i tsánda | çanta | i. | Η τσάντα είναι βαριά. | Çanta ağır. | |
τα ρούχα | ta rúha | kıyafetler | i. | Τα ρούχα είναι στη ντουλάπα. | Kıyafetler dolapta. | |
το παπούτσι | to papútsi | ayakkabı | i. | Το παπούτσι είναι μικρό. | Ayakkabı küçük. | |
η έκπτωση | i ékptosi | indirim | i. | Η έκπτωση είναι είκοσι τοις εκατό. | İndirim yüzde yirmi. | |
το ευρώ | to evró | avro | i. | Το ευρώ είναι το νόμισμα της Ελλάδας. | Avro, Yunanistan'ın para birimidir. | |
κοστίζει | kostízi | mal olmak, tutmak | f. | Πόσο κοστίζει αυτό; | Bu ne kadar tutuyor? | |
ανοιχτός | anihtós | açık | s. | Ο φούρνος είναι ανοιχτός. | Fırın açık. | | κλειστός
κλειστός | klistós | kapalı | s. | Ο φούρνος είναι κλειστός την Κυριακή. | Fırın pazar günü kapalı. | | ανοιχτός
πουλάω | puláo | satmak | f. | Πουλάω το παλιό μου αυτοκίνητο. | Eski arabamı satıyorum. | | αγοράζω
δοκιμάζω | dokimázo | denemek, tatmak | f. | Δοκιμάζω το φόρεμα. | Elbiseyi deniyorum. | |
το νόμισμα | to nómizma | bozuk para, para birimi | i. | Το νόμισμα έπεσε κάτω. | Bozuk para yere düştü. | |
"""),
("A2", "İş ve Okul", """
η δουλειά | i duliá | iş | i. | Η δουλειά μου είναι ενδιαφέρουσα. | İşim ilginç. | |
ο δάσκαλος | o dáskalos | öğretmen | i. | Ο δάσκαλος εξηγεί το μάθημα. | Öğretmen dersi anlatıyor. | | ο μαθητής
ο μαθητής | o mathitís | öğrenci | i. | Ο μαθητής γράφει στο τετράδιο. | Öğrenci deftere yazıyor. | | ο δάσκαλος
το μάθημα | to máthima | ders | i. | Το μάθημα αρχίζει στις εννέα. | Ders dokuzda başlıyor. | |
το βιβλίο | to vivlío | kitap | i. | Το βιβλίο είναι ενδιαφέρον. | Kitap ilginç. | |
το τετράδιο | to tetrádio | defter | i. | Το τετράδιο είναι γεμάτο σημειώσεις. | Defter notlarla dolu. | |
η γλώσσα | i glósa | dil | i. | Η γλώσσα είναι δύσκολη αλλά ωραία. | Dil zor ama güzel. | |
η ερώτηση | i erótisi | soru | i. | Η ερώτηση είναι εύκολη. | Soru kolay. | | η απάντηση
η απάντηση | i apándisi | cevap | i. | Η απάντηση είναι σωστή. | Cevap doğru. | | η ερώτηση
το γραφείο | to grafío | ofis, çalışma masası | i. | Το γραφείο είναι στον τρίτο όροφο. | Ofis üçüncü katta. | |
ο υπολογιστής | o ipoloyistís | bilgisayar | i. | Ο υπολογιστής δεν λειτουργεί. | Bilgisayar çalışmıyor. | |
η συνάντηση | i sinándisi | toplantı, buluşma | i. | Η συνάντηση είναι στις δέκα. | Toplantı saat onda. | |
σωστός | sostós | doğru | s. | Ο αριθμός είναι σωστός. | Sayı doğru. | | λάθος
το λάθος | to láthos | hata, yanlış | i. | Το λάθος είναι μικρό. | Hata küçük. | |
εξηγώ | eksigó | açıklamak, anlatmak | f. | Εξηγώ τον κανόνα στους μαθητές. | Kuralı öğrencilere açıklıyorum. | |
"""),
("A2", "Ulaşım ve Seyahat", """
το αυτοκίνητο | to aftokínito | araba | i. | Το αυτοκίνητο είναι στο γκαράζ. | Araba garajda. | |
το τρένο | to tréno | tren | i. | Το τρένο φεύγει στις έξι. | Tren altıda kalkıyor. | |
το πλοίο | to plío | gemi | i. | Το πλοίο πηγαίνει στη Σαντορίνη. | Gemi Santorini'ye gidiyor. | |
το αεροπλάνο | to aeropláno | uçak | i. | Το αεροπλάνο προσγειώνεται. | Uçak iniyor. | |
το ταξί | to taksí | taksi | i. | Το ταξί περιμένει έξω. | Taksi dışarıda bekliyor. | |
το εισιτήριο | to isitírio | bilet | i. | Το εισιτήριο κοστίζει δέκα ευρώ. | Bilet on avro. | |
το ταξίδι | to taksídi | yolculuk, seyahat | i. | Το ταξίδι είναι μεγάλο. | Yolculuk uzun. | |
οι διακοπές | i diakopés | tatil | i. | Οι διακοπές τελειώνουν αύριο. | Tatil yarın bitiyor. | |
η βαλίτσα | i valítsa | bavul | i. | Η βαλίτσα είναι πολύ βαριά. | Bavul çok ağır. | |
το διαβατήριο | to diavatírio | pasaport | i. | Το διαβατήριο είναι στην τσάντα. | Pasaport çantada. | |
ο χάρτης | o hártis | harita | i. | Ο χάρτης δείχνει τον δρόμο. | Harita yolu gösteriyor. | |
φτάνω | ftáno | varmak, ulaşmak | f. | Φτάνω στην Αθήνα το βράδυ. | Atina'ya akşam varıyorum. | |
ταξιδεύω | taksidévo | seyahat etmek | f. | Ταξιδεύω κάθε καλοκαίρι. | Her yaz seyahat ediyorum. | |
η άφιξη | i áfiksi | varış | i. | Η άφιξη είναι στις τρεις. | Varış saat üçte. | | η αναχώρηση
η αναχώρηση | i anahórisi | kalkış, hareket | i. | Η αναχώρηση είναι στις δέκα. | Kalkış saat onda. | | η άφιξη
"""),
("A2", "Duygular ve Sosyal Hayat", """
η αγάπη | i agápi | sevgi, aşk | i. | Η αγάπη είναι δύναμη. | Sevgi güçtür. | | το μίσος
η χαρά | i hará | sevinç, neşe | i. | Η χαρά της είναι μεγάλη. | Sevinci çok büyük. | | η λύπη
ο φόβος | o fóvos | korku | i. | Ο φόβος είναι φυσικός. | Korku doğaldır. | |
φοβάμαι | fováme | korkmak | f. | Φοβάμαι τα σκυλιά. | Köpeklerden korkuyorum. | |
χαίρομαι | hérome | sevinmek | f. | Χαίρομαι που σε βλέπω. | Seni gördüğüme sevindim. | |
νιώθω | niótho | hissetmek | f. | Νιώθω καλά σήμερα. | Bugün iyi hissediyorum. | αισθάνομαι |
γελάω | yeláo | gülmek | f. | Γελάω με τα αστεία του. | Şakalarına gülüyorum. | | κλαίω
κλαίω | kléo | ağlamak | f. | Κλαίω όταν βλέπω λυπημένες ταινίες. | Hüzünlü film izleyince ağlıyorum. | | γελάω
θυμώνω | thimóno | kızmak, sinirlenmek | f. | Θυμώνω όταν αργείς. | Geç kaldığında sinirleniyorum. | |
ήσυχος | ísihos | sakin, sessiz | s. | Ο δρόμος είναι ήσυχος το βράδυ. | Sokak akşamları sessiz. | | θορυβώδης
η φιλία | i filía | arkadaşlık, dostluk | i. | Η φιλία είναι σημαντική. | Arkadaşlık önemlidir. | |
το δώρο | to dóro | hediye | i. | Το δώρο είναι για σένα. | Hediye senin için. | |
τα γενέθλια | ta yenéthlia | doğum günü | i. | Τα γενέθλια της Μαρίας είναι αύριο. | Maria'nın doğum günü yarın. | |
το πάρτι | to párti | parti | i. | Το πάρτι αρχίζει στις εννέα. | Parti dokuzda başlıyor. | |
συγχαρητήρια | sinharitíria | tebrikler | ünl. | Συγχαρητήρια για τη νέα δουλειά! | Yeni işin için tebrikler! | |
"""),
]

# ── Ek desteler: araclar/veri/<seviye>_<nn>.txt ─────────────────────────────
# Dosya biçimi:   ## Deste adı   satırı, ardından 15 kelime satırı (yukarıdaki biçimde).
# Mevcut kelime ve deste kimlikleri sabit kalır; yeni dosyalar yalnızca sona eklenmeli.
import os, glob, unicodedata
LEVELS = ["A1", "A2", "B1", "B2", "C1", "C2"]
HERE = os.path.dirname(os.path.abspath(__file__))
TODAY = "2026-12-10"
POS_OK = {"i.", "f.", "s.", "zf.", "zm.", "ed.", "bağ.", "ünl."}

def parse_file(path):
    out, cur = [], None
    for raw in open(path, encoding="utf-8"):
        line = raw.strip()
        if not line or line.startswith("#!"):
            continue
        if line.startswith("##"):
            cur = [line[2:].strip(), []]
            out.append(cur)
        elif cur is not None:
            cur[1].append(line)
    return out

file_decks = {l: [] for l in LEVELS}
for path in sorted(glob.glob(os.path.join(HERE, "veri", "*.txt"))):
    lvl = os.path.basename(path).split("_")[0].upper()
    for name, rows in parse_file(path):
        file_decks[lvl].append((name, rows, os.path.basename(path)))

words, decks, problems = [], [], []
seen = {}
new_wid = 2000
base_wid = 1000
def key(w):
    w = re.sub(r"^(ο|η|το|οι|τα)\s+", "", w.strip().lower())
    return unicodedata.normalize("NFC", w)

def add_word(r, did, where, wid):
    p = [x.strip() for x in r.split("|")]
    if len(p) != 8:
        problems.append(f"[{where}] Bozuk satır ({len(p)} alan): {r[:70]}")
        return False
    w, ph, m, pos, ex, extr, syn, ant = p
    if not (w and ph and m and ex and extr):
        problems.append(f"[{where}] Eksik alan: {w}")
    if pos not in POS_OK:
        problems.append(f"[{where}] Bilinmeyen tür '{pos}': {w}")
    if not re.search(r"(?<!\w)" + re.escape(w) + r"(?!\w)", ex, re.IGNORECASE):
        problems.append(f"[{where}] Örnekte kelime yok: {w} / {ex}")
    if re.search(r"[Ͱ-Ͽἀ-῿]", ph) or re.search(r"[Ͱ-Ͽ]", extr):
        problems.append(f"[{where}] Okunuş/çeviride Yunan harfi: {w} / {ph}")
    if re.search(r"[άέήίόύώΐΰ]", w) and not re.search(r"[áéíóúý]", ph) and len(ph) > 4:
        problems.append(f"[{where}] Okunuşta vurgu yok: {w} / {ph}")
    if len(w.replace("'", " ").split()) != len(ph.replace("'", " ").split()):
        problems.append(f"[{where}] Okunuş kelime sayısı tutmuyor: {w} / {ph}")
    if re.search(r"\([^)]*[,/][^)]*\)", m):
        problems.append(f"[{where}] Parantez içinde ayraç: {w} / {m}")
    k = key(w)
    if k in seen:
        problems.append(f"[{where}] Tekrar: {w} (önce: {seen[k]})")
    seen[k] = where
    o = {"id": str(wid), "deckId": did, "word": w, "meaning": m, "phonetic": ph, "pos": pos,
         "example": ex, "exampleTr": extr, "streakCount": 0, "reviewStep": 0,
         "nextReview": None, "level": "new", "addedDate": TODAY}
    if syn: o["syn"] = [s.strip() for s in syn.split(";") if s.strip()]
    if ant: o["ant"] = [s.strip() for s in ant.split(";") if s.strip()]
    words.append(o)
    return True

stats = {}
for lvl in LEVELS:
    n_in_lvl = 0
    # 1) Betiğin içindeki ilk 20 deste (kimlikleri gr_01..gr_20)
    for di, (dl, name, block) in enumerate(DECKS, 1):
        if dl != lvl: continue
        n_in_lvl += 1
        did = f"gr_{di:02d}"
        decks.append({"id": did, "name": f"{lvl} · Deste {n_in_lvl} — {name}", "level": lvl,
                      "createdDate": TODAY, "completedDate": None, "status": "locked"})
        rows = [r for r in block.strip().split("\n") if r.strip()]
        for r in rows:
            if add_word(r, did, name, base_wid): base_wid += 1
    # 2) veri/ klasöründeki desteler
    for fi, (name, rows, fname) in enumerate(file_decks[lvl], 1):
        n_in_lvl += 1
        did = f"gr_{lvl.lower()}_{fi:03d}"
        if len(rows) != 15:
            problems.append(f"[{fname}] {name}: {len(rows)} kelime (15 olmalı)")
        decks.append({"id": did, "name": f"{lvl} · Deste {n_in_lvl} — {name}", "level": lvl,
                      "createdDate": TODAY, "completedDate": None, "status": "locked"})
        for r in rows:
            if add_word(r, did, f"{fname}/{name}", new_wid): new_wid += 1
    stats[lvl] = sum(1 for w in words if w["deckId"] in {d["id"] for d in decks if d["level"] == lvl})

decks[0]["status"] = "active"
out = {"words": words, "decks": decks, "settings": {"deckSize": 15, "fuzzy": 1}}
with open(sys.argv[1], "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, separators=(",", ":"))
print(f"{len(words)} kelime, {len(decks)} deste  |  " + "  ".join(f"{l}:{stats[l]}" for l in LEVELS))
print("\n".join(problems) or "Sorun yok")