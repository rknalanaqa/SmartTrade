[app]
# (str) عنوان التطبيق الذي سيظهر للمستخدم
title = SmartTrade AI

# (str) اسم الحزمة (Package name) - يفضل أن يكون فريداً
package.name = smarttrade_analyzer

# (str) النطاق البرمجي (Domain)
package.domain = org.smarttrade

# (str) مكان ملف الكود الرئيسي
source.dir = .

# (list) الملفات التي سيتم تضمينها (الصور، الكود، إلخ)
source.include_exts = py,png,jpg,kv,atlas

# (str) إصدار التطبيق
version = 0.1

# (list) المكتبات المطلوبة (مهم جداً لعمل المؤشرات)
# لاحظ أننا أضفنا yfinance و pandas و requests لضمان جلب البيانات
requirements = python3,kivy,yfinance,pandas,requests,lxml,certifi

# (str) أيقونة التطبيق (يجب أن تضع صورة باسم icon.png في المجلد)
# icon.filename = %(source.dir)s/icon.png

# (list) الصلاحيات المطلوبة (التطبيق يحتاج إنترنت لجلب الأسعار)
android.permissions = INTERNET

# (int) مستوى الـ API المستهدف (33 متوافق مع أحدث إصدارات أندرويد)
android.api = 33

# (str) اتجاه الشاشة (عمودي)
orientation = portrait

# (bool) تفعيل الشاشة الافتتاحية (Splash screen)
# presplash.filename = %(source.dir)s/splash.png

[buildozer]
# (int) مستوى التفاصيل عند البناء (2 تعني إظهار الأخطاء بوضوح)
log_level = 2
