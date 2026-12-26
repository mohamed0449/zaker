# Zaker: سجل التقدم

## الأسبوع 1، اليوم 1 (2026-12-25): تجهيز بيئة الشغل

**اللي اتعمل**
- virtual environment في `.venv` بـ Python 3.12.10
- إضافة Git للـ PATH عشان يشتغل من PowerShell
- `.gitignore` بيتجاهل `.venv` و`.env`
- أول commit، ورفع المشروع على GitHub

**اللي اتعلمته**
- كل مشروع ليه virtual environment، عشان نسخ الـ libraries ما تتعارضش.
- الـ activation بتخلي `python` و`pip` يشاوروا على `.venv` في الـ Terminal المفتوح بس.
- `git add` بيجهّز التعديلات، و`git commit` بيحفظها على جهازي، و`git push` بيرفعها على GitHub.
- `.venv` ما بيترفعش لأنه كبير وبيتعمل من جديد بسهولة. `.env` ما بيترفعش لأن فيه أسرار زي الـ API key.

**مشاكل قابلتني وحلها**
- الـ virtual environment اتعملت في مكان غلط: أكتب `.venv` لوحدها وأنا واقف في فولدر المشروع.
- `git` مش معروف في PowerShell: أضيف فولدر `Git\cmd` للـ PATH وأفتح VS Code من جديد.
- `Authentication failed` مع الـ push: تسجيل الدخول من المتصفح بدل الباسورد.

**محتاج مراجعة**
- الفرق بين `.venv` و`.env`
- ترتيب الأوامر بعد أي تعديل: add ثم commit ثم push

**أوامر بداية كل يوم**
```powershell
.\.venv\Scripts\Activate.ps1
python --version
```

**الجاي:** اليوم 2، مراجعة functions وlists وdictionaries


## الأسبوع 1، اليوم 2 (2026-12-26): functions وlists وdictionaries

**اللي اتعمل** (في `day2.py`)
- `pages`: ‏list من dictionaries، كل صفحة فيها `number` و`content`
- `get_page_content`: بترجّع نص الصفحة برقمها، أو `None` لو مش موجودة
- `search_pages`: بترجّع كل الصفحات اللي فيها الكلمة، من غير فرق بين الحروف الكبيرة والصغيرة
- `show_results`: بتعرض النتايج مع رقم الصفحة

**اللي اتعلمته**
- الـ index بيبدأ من 0، وده غير رقم الصفحة اللي المستخدم بيشوفه.
- `IndexError` يعني المكان مش موجود في الـ list، و`KeyError` يعني الـ key مش موجود في الـ dictionary.
- `print` بيعرض على الشاشة، و`return` بيسلّم القيمة للكود اللي نادى الـ function.
- `return` بتنهي الـ function فورًا، حتى لو في نص الـ loop.
- عشان أجمّع كل النتايج: list فاضية، وبعدها `append` جوه الـ loop، و`return` بعد الـ loop.
- البحث بالكلمة بيطابق الحروف مش المعنى: `force` مش بتلاقي `Newton's Laws of Motion`. الحل هييجي مع الـ embeddings في الأسبوع 3.

**محتاج مراجعة**
- function من غير `return` بترجّع `None`
- مكان `return` بالنسبة للـ loop
- رسالة الـ commit توصف التعديل، مش اسم الملف

**الجاي:** اليوم 3، التعامل مع الملفات وJSON والأخطاء


## الأسبوع 1، اليوم 3 (2026-12-26): الملفات وJSON والأخطاء

**اللي اتعمل** (في `day3.py`)
- `save_pages`: بتحفظ الصفحات في ملف JSON، والعربي بيفضل مقروء
- `load_pages`: بتقرا الصفحات من الملف، ولو مش موجود بتطبع رسالة وترجّع `[]`
- ربط الـ functions ببعض: قراية من `pages.json`، وبحث بكلمة الطالب بيكتبها، وعرض النتيجة برقم الصفحة

**اللي اتعلمته**
- `"w"` بتمسح محتوى الملف وتكتب من الأول، و`"r"` للقراءة.
- `json.dump` بتحفظ في الملف، و`json.load` بترجّع البيانات منه.
- `encoding="utf-8"` و`ensure_ascii=False` عشان العربي.
- الـ error بيتقري من آخر سطر: النوع والسبب، وبعده اسم الملف ورقم السطر.
- `try` / `except` بتمسك نوع الـ error المكتوب بس، وده بيخلي الأخطاء التانية تظهر باسمها الحقيقي.
- `input` بترجّع اللي المستخدم كتبه كـ string.
- ناتج function ممكن يدخل في اللي بعدها: `load_pages` ثم `search_pages` ثم `show_results`.

**مشاكل قابلتني وحلها**
- `NameError: name 'json' is not defined`: كنت محدد جزء من الكود، وCode Runner شغّل الجزء ده بس. الحل: أشغّل الملف كله بـ `python day3.py`.

**محتاج مراجعة**
- الفرق بين `None` و`[]` و`0`
- `return` جوه الـ loop (أول نتيجة) وبعد الـ loop (كل النتايج)
- `len` بترجّع العدد، مش العناصر

**الجاي:** اليوم 4، يعني إيه LLM وtokens وprompt، وأول مكالمة من Python
