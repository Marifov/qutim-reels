# sana -> 3 ta reels (ertalabki 4-si pastdagi M da). (shablon, palitra, ma'lumot, izoh matni). Palitra: D qora, I ivory, V binafsha
SLOTS=['12:30','18:30','21:00']
TAG='\n\nQutingni yarat: qutim.uz\nTelegram: @qutimuzbot\n\n#qutim #sirlixat #yangiyil #yangiyil2027 #dostlar'
P={
'2026-12-21':[
 ('count','D',('11','kun qoldi','Bugun o‘z qutingni yarat.'),'Yangi yilga 11 kun. Qutini qancha erta yaratsang, shuncha ko‘p xat yig‘iladi. Bugun boshlaymizmi?'),
 ('draft','I',(['Yaxshimisan?','Seni sog‘indim','O‘sha kun uchun rahmat'],'Yozib, keyin o‘chirgan xabaring bormi?','Uni qutiga yoz.'),'Hammamizda yuborilmagan bitta xabar bor. Uni ismingni yozmasdan ham yuborsang bo‘ladi.'),
 ('steps','V',('QUTIM nima?',['Qutingni yaratasan','Havolani do‘stlarga yuborasan','Ular senga sirli xat yozadi','1-yanvarda hammasi ochiladi']),'QUTIM to‘rt qadamda. Saqlab qo‘y va do‘stingga yubor.')],
'2026-12-22':[
 ('chat','I',([(0,'Esingdami, 1-sinfda bir partada o‘tirardik?'),(1,'Qalamimni olib qo‘yarding'),(0,'Hali ham qaytarmadim'),(1,'Bilaman'),(0,'10 yildan beri do‘stmiz-a')],'Eng eski do‘stingga xat yoz.'),'Eng eski do‘sting kim? Uni izohda belgila, keyin unga xat yoz.'),
 ('type','D',['Sinfda bir jim bola bor edi.','Yil bo‘yi deyarli gapirmadi.','Lekin eng uzun xatni…','…o‘sha yozdi.'],'Ba’zi odamlar gapirmaydi, yozadi. Sening sinfingda ham shunday odam bormi?'),
 ('poll','V',('Senga birinchi bo‘lib kim xat yozadi?',['Eng yaqin do‘stim','Sinfdoshim','Opam yoki akam','Kutilmagan odam']),'A, B, C yoki D? Izohda yoz. 1-yanvarda tekshiramiz.')],
'2026-12-23':[
 ('draft','V',(['Ustoz, meni eslaysizmi?','«Sen uddalaysan» degandingiz','Uddaladim. Rahmat'],'Shu gapni kimga yozasan?','Ustozingga bugun yoz.'),'«Sen uddalaysan» degan ustozing bormi? Bugun unga ikki qator yoz.'),
 ('chat','D',([(0,'Qayerdasan?'),(1,'5 daqiqada boraman'),(0,'Hali uydamisan?'),(1,'Yo‘q, yo‘ldaman'),(0,'Orqangda televizor ovozi-ku')],'Shu do‘stingga xat yoz.'),'Har bir davrada shunaqa bitta do‘st bor. Belgila uni, o‘zi biladi.'),
 ('letter','I',('Sirli xat keldi','O‘sha kuni bitta xabaring kayfiyatimni o‘zgartirgandi.','ismsiz'),'Ba’zan bitta xabar butun kunni o‘zgartiradi. Sen kimning kunini yaxshilagansan?')],
'2026-12-24':[
 ('chat','D',([(0,'Oyi, uxladingizmi?'),(1,'Yo‘q, nima bo‘ldi?'),(0,'Hech narsa'),(1,'Ovqat yedingmi?'),(0,'Ha. Shunchaki…')],'Aytolmaganingni yozib qo‘y.'),'Aytish qiyin bo‘lsa, yozish osonroq. Bugun ota-onangga bitta xat.'),
 ('notif','V',('1-yanvar',['Senga sirli xat keldi','Yana bitta sirli xat','Kimdir ismini yozmadi','Yana 4 ta xat bor'],'Yangi yil kechasi telefoning shunday bo‘lsin.'),'Yangi yil kechasi telefoningda nima chiqishini xohlaysan?'),
 ('puzzle','I',('Meni yig‘ing!','Rasming bo‘laklarga bo‘linadi. Har bir do‘sting bittasini ochadi.'),'QUTIM PUZZLE: rasmingni do‘stlaring bo‘lakma-bo‘lak yig‘adi. Har bo‘lakda bitta tilak.')],
'2026-12-25':[
 ('chat','I',([(0,'Sinf, bir gap bor'),(1,'Nima?'),(0,'Qutim ochdim, havolani tashlayman'),(1,'Kim yozganini bilmaymizmi?'),(0,'1-yanvargacha yo‘q')],'Havolangni sinf guruhiga tashla.'),'Bir hafta qoldi. Sinf guruhiga havola tashla va kim birinchi yozishini kut.'),
 ('type','V',['Onang har kuni so‘raydi:','«Yetib oldingmi?»','Bu savol emas.','Bu «Seni yaxshi ko‘raman» degani.'],'Mehr har doim ham uch so‘z bilan aytilmaydi. Onangga bugun javob yoz.'),
 ('poll','D',('Qaysi xatni kutyapsan?',['«Rahmat» degan','«Kechir» degan','«Yoqtiraman» degan','Kulgili xotira']),'A, B, C, D. Rostini yoz, hech kimga aytmaymiz.')],
'2026-12-26':[
 ('chat','V',([(0,'Hali ham xafamisan?'),(1,'…'),(0,'O‘shanda noto‘g‘ri qildim'),(1,'Bilaman'),(0,'Kechir')],'Yangi yilga xafa bo‘lib kirmaylik.'),'Yangi yilga xafagarchilikni olib o‘tmaylik. Bir og‘iz «kechir» yetadi.'),
 ('draft','D',(['Kechir','O‘shanda seni tinglamadim','Gaplashsak bo‘ladimi?'],'Hali kech emas.','Birinchi bo‘lib sen yoz.'),'Kim birinchi yozsa, o‘sha yutqazmaydi. O‘sha yarashtiradi.'),
 ('letter','V',('Bu xat kimdan?','Hali ham choyingga ikki qoshiq shakar solasanmi?','topib ko‘r'),'Bitta savoldan kimligini topa olarmiding? Do‘stingga shunaqa ishorali xat yoz.')],
'2026-12-27':[
 ('draft','D',(['Hey, sen','Bu yil oson bo‘lmadi','Lekin uddalading'],'O‘zingga oxirgi marta qachon yozgansan?','Bugun o‘zingga yoz.'),'Shuncha yo‘lni bosib o‘tding. Bugun o‘zingga ikki qator iliq gap yoz.'),
 ('chat','I',([(0,'Ko‘ylagimni ko‘rdingmi?'),(1,'Yo‘q'),(0,'Hikoyangda egningda-ku'),(1,'Ha, o‘sha. Yaqin ekan'),(0,'Uyda gaplashamiz')],'Baribir birinchi xatni u yozadi.'),'Kuniga uch marta urishadi, bir kun ko‘rmasa sog‘inadi. Belgila uni.'),
 ('steps','D',('Nima yozishni bilmayapsanmi?',['«Senga aytmagan gapim bor…»','«Esingdami, o‘shanda…»','«Sen bo‘lmaganingda…»','Davomi o‘zi keladi']),'Xatni boshlash uchun uchta gap. Saqlab qo‘y, asqatadi.')],
'2026-12-28':[
 ('chat','I',([(0,'Senda soat nechi?'),(1,'Ertalab 6'),(0,'Bizda kechki 9'),(1,'Baribir birinchi senga yozdim'),(0,'Sog‘indim')],'Uzoqdagi odamingga xat qoldir.'),'Boshqa shaharda, boshqa davlatda. Xat masofani bilmaydi. Kimga yozasan?'),
 ('type','D',['Bir paytlar har kuni ko‘rishardik.','Endi bitta kunni kelishishga…','…bir oy ketadi.','Lekin xat yozishga bir daqiqa yetadi.'],'Katta bo‘lish shu ekan. Ko‘rishguncha bitta xat yozib tur.'),
 ('puzzle','V',('Mening bir bo‘lagim sensan.','Do‘stlaring bo‘lakma-bo‘lak seni yig‘adi.'),'Oxirgi bo‘lakni kim ochadi? Rasmingni qo‘y va do‘stlaringni chaqir.')],
'2026-12-29':[
 ('draft','V',(['Sen bo‘lmaganingda bu yil…','…ancha zerikarli o‘tardi','Rahmat senga'],'Uch kun qoldi. Birinchi kimga yozasan?','Bugun yoz.'),'Uch kun, uch kishi, uch jumla. Birinchisi kim?'),
 ('notif','D',('1-yanvar',['Eski sinfdoshingdan xat','Ustozingdan ikki qator','Ismsiz: «Sendan faxrlanaman»','Yana 7 ta xat bor'],'Kimdan kelishini xohlarding?'),'Bitta odamni tanla: kimdan xat kelsa, eng ko‘p quvonasan?'),
 ('steps','I',('Butun sinfga bitta quti',['Sinf qutisini yarating','Havolani guruhga tashlang','Hamma bir-biriga yozsin','Yangi yilda birga oching']),'Sinf yoki jamoa qutisi: bitta havola, hamma uchun. Guruh sardorini belgilang.')],
'2026-12-30':[
 ('chat','D',([(0,'Xatni yozdingmi?'),(1,'Ertaga yozaman'),(0,'Kecha ham shunday deding'),(1,'Bugun aniq'),(0,'Ikki kun qoldi')],'Ertaga emas, bugun yoz.'),'«Ertaga yozaman» deganing uchun eslatma. Ikki kun qoldi.'),
 ('chat','V',([(0,'Uxladingmi?'),(1,'Yo‘q'),(0,'Bir gap aytaymi?'),(1,'Ayt'),(0,'Mayli, 1-yanvarda bilasan')],'Eng qiyin kutish shu.'),'Shunaqa yozib, keyin jim bo‘lib qoladigan do‘stingni belgila.'),
 ('poll','I',('Yangi yil kirganda birinchi nima qilasan?',['Xatlarni o‘qiyman','Kim yozganini topaman','Do‘stimga qo‘ng‘iroq','Hammasini']),'Ertaga yarim tunda qutilar ochiladi. Rejang qanday? A, B, C yoki D?')],
'2026-12-31':[
 ('chat','V',([(0,'Nechta xat keldi?'),(1,'Aytmayman'),(0,'Hech bo‘lmasa bittami?'),(1,'Yarim tunda bilaman'),(0,'Men ham kutyapman')],'Bugun yarim tunda qutilar ochiladi.'),'Bugun yarim tunda qutilar ochiladi. Sening qutingda nechta xat bor?'),
 ('type','D',['Shu yil kimdir seni kuldirdi.','Kimdir yoningda turdi.','Kimdir jimgina duo qildi.','Ularga bir og‘iz rahmat ayt.'],'Yil tugashidan oldin bir odamga rahmat ayt. Kimga aytasan?'),
 ('letter','D',('Bir necha soat qoldi','Bu yil sen bilan o‘tgan kunlar uchun rahmat.','ochishga tayyormisan?'),'Yarim tunda hammasi ochiladi. Yangi yiling iliq so‘zlar bilan boshlansin!')],
}
POSTS=[dict(id=f'{d}_{s.replace(":","")}',date=d,time=s,tpl=x[0],pal=x[1],data=x[2],caption=x[3]+TAG) for d,v in P.items() for s,x in zip(SLOTS,v)]

# Ertalabki 4-reels. Oxiriga qo'shiladi: eski postlarning tartib raqami (musiqa, fon) o'zgarmasin
M={
'2026-12-22':('chat','D',([(0,'Turdingmi?'),(1,'Ha, turdim'),(0,'Dars boshlanib bo‘ldi'),(1,'Bugun yakshanba emasmi?'),(0,'Seshanba')],'Seni uyg‘otadigan do‘stingga xat yoz.'),'Har kimning shunaqa «budilnik» do‘sti bor. Belgila uni, keyin bitta xat yoz.'),
'2026-12-23':('type','I',['Maktabga doim birga borgan…','…bitta odam bor edi.','Ko‘p gapirmasdi.','Lekin yo‘l qisqa tuyulardi.'],'Maktabga kim bilan borgansan? Uni belgila.'),
'2026-12-24':('draft','V',(['Xayrli tong!','Bugun imtihoning bor-a','Senga ishonaman'],'Kimga shuni yozmoqchisan?','Bugun yubor.'),'Bir og‘iz «senga ishonaman» kimningdir kunini boshqacha boshlaydi. Kimga yozasan?'),
'2026-12-25':('letter','V',('Ertalabki xat','Kecha kulganingni ko‘rib, menga ham yengil bo‘ldi.','yoningdagi odam'),'Kulgingni kimdir payqaydi. Sen kimning kulgisini yaxshi ko‘rasan?'),
'2026-12-26':('poll','I',('Ertalab birinchi nima qilasan?',['Telefonni ochaman','Yana 5 daqiqa uxlayman','Choy ichaman','Kimgadir yozaman']),'A, B, C yoki D? Rostini yoz.'),
'2026-12-27':('chat','V',([(0,'Bugun nima qilyapsan?'),(1,'Hech narsa'),(0,'Men ham'),(1,'Birga hech narsa qilamizmi?'),(0,'Chiqyapman')],'Eng yaxshi kunlar shunday boshlanadi.'),'Birga hech narsa qilmasdan ham zerikmaydigan do‘stingni belgila.'),
'2026-12-28':('steps','I',('Ertalabki 1 daqiqa',['Bitta odamni esla','Undan bitta xotira top','Ikki qator yoz','Ismingni yozma']),'Bir daqiqada bitta xat. Saqlab qo‘y va bugun sinab ko‘r.'),
'2026-12-29':('type','D',['Buving telefonda sekin yozadi.','Harflarni bittalab teradi.','Lekin har bayramda…','…birinchi bo‘lib u tabriklaydi.'],'Bu yil birinchi bo‘lib sen tabriklasang-chi?'),
'2026-12-30':('letter','I',('Ertaga oxirgi kun','Bu yil qiyin bo‘ldi. Lekin sen bor eding.','rahmat senga'),'Qiyin kunlarda yoningda kim bor edi? Unga bugun yoz.'),
'2026-12-31':('notif','I',('1-yanvar',['Senga birinchi tabrik keldi','Eski do‘stingdan xat','Kimdir seni sog‘inibdi','Yana 9 ta xat bor'],'Bugun kimga yozib ulgurasan?'),'Yilning oxirgi tongi. Yarim tungacha kimga yozib ulgurasan?'),
}
POSTS+=[dict(id=f'{d}_0830',date=d,time='08:30',tpl=x[0],pal=x[1],data=x[2],caption=x[3]+TAG) for d,x in M.items()]
