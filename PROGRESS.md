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
