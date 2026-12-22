# QUTIM reels: 21-dekabr 3 ta, 22–31-dekabr kuniga 4 ta

GitHub Actions har 15 daqiqada uyg'onadi va vaqti kelgan reelsni (08:30, 12:30, 18:30, 21:00, Toshkent) Instagramga joylaydi. Server, kompyuter yoki Claude ochiq turishi shart emas. 31-dekabrdan keyin hech narsa chiqmaydi.

## Bir martalik sozlash
1. Bu papka **ochiq (public)** repoda turishi kerak: Instagram videoni ochiq havoladan oladi. `github-actions/reels.yml` faylini `.github/workflows/` ichiga ko‘chiring.
2. QUTIM Instagram akkaunti Business yoki Creator bo'lsin.
3. developers.facebook.com/apps → ilova yarating → Instagram → "API setup with Instagram business login" → QUTIM akkauntini qo'shing → token yarating. Ruxsatlar: `instagram_business_basic`, `instagram_business_content_publish`.
4. Repo → Settings → Secrets and variables → Actions:
   - Secrets: `IG_TOKEN` = token
   - Variables: `IG_USERNAME` = QUTIM akkaunti nomi, @ belgisiz
5. Actions → QUTIM reels → Run workflow ("Faqat tekshirish" yoqilgan holda). "Hammasi tayyor." chiqsa, bo'ldi.

Token va IG_USERNAME kiritilishi bilan joylash boshlanadi. Tokenni chatga yoki kodga yozmang.

## Himoya
- Token boshqa akkauntniki bo'lsa, to'xtaydi.
- Joylashdan oldin akkauntdagi postlarni tekshiradi, bir reels ikki marta chiqmaydi.
- Xato bo'lsa, shu kun ichida qayta urinadi. Kechagi o'tib ketgan postlar ertasiga chiqmaydi.
- To'xtatish: Actions → QUTIM reels → ··· → Disable workflow.

## O'zgartirish
Matnlar `scripts.py` da. Videolarni qayta chiqarish: `fonts/` ni o'rnating, `pip install cairocffi numpy scipy opencv-python-headless`, keyin `python3 render.py`. Izohlar `posts.json` da. Sinov: `python3 test_post.py`.
