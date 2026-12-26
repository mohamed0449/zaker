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
