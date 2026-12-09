# ReliefWeb Data Pipeline (Web Scraping → JSON → SQLite → Preprocessing)

مشروع تعليمي متكامل يوضح دورة معالجة البيانات خطوة بخطوة: جمع التقارير الإنسانية من [ReliefWeb](https://reliefweb.int)، ثم قراءة JSON، ثم التخزين والاستعلام عبر SQLite، وأخيراً التنظيف والتحضير للتحليل.

## مراحل المشروع
1. `01_Web_Scraping/scrape_reliefweb.py` — استخراج التقارير (الدولة، العنوان، الملخص، الرابط) وحفظها بصيغتي CSV وJSON في مجلد `data/`.
2. `02_JSON/read_json.ipynb` — قراءة ملف JSON وفحص البنية والحقول المفقودة وأكثر الدول تكراراً.
3. `03_SQL/read_sql.ipynb` — استيراد البيانات إلى قاعدة بيانات SQLite (`data/reliefweb.db`) وتنفيذ استعلامات SQL تحليلية.
4. `04_Data_Preprocessing/preprocessing.ipynb` — تنظيف النصوص، إزالة التكرارات، حساب أطوال النصوص، وتصدير النسخة المنظفة.

## طريقة التشغيل
```bash
pip install -r requirements.txt
python 01_Web_Scraping/scrape_reliefweb.py --limit 100
jupyter notebook
```
*(البيانات المجمعة في `data/` لا تُرفع إلى GitHub وتُنشأ محلياً عند التشغيل).*
