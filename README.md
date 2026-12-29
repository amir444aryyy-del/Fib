# Nebula Runner

بازی شوت‌ام‌آپ عمودی با **Pygame** — مخصوص **Pydroid 3** و گوشی اندروید.

> این پروژه با **Pygame** نوشته شده، نه Kivy.
> روی Pydroid 3 مستقیم اجرا می‌شود.
> برای APK از **Buildozer + pygame** استفاده می‌شود (نیازی به کد Kivy نیست).

## اجرا روی گوشی با Pydroid 3

1. از Play Store نصب کن: **Pydroid 3**
2. در Pydroid: Pip → نصب `pygame`
3. فایل `main.py` یا `nebula_runner.py` را باز کن
4. دکمه Run

اگر صفحه سیاه ماند، در SETTINGS گرافیک را روی LOW بگذار یا دوباره Run بزن.

### کنترل
- لمس و کشیدن = حرکت سفینه
- دکمه‌های بزرگ منو
- Space = Boost (اگر کیبورد باشد)

## اجرا روی کامپیوتر

```bash
pip install pygame
python main.py
```

## ساخت APK (لینوکس / WSL)

```bash
pip install buildozer cython
buildozer android debug
```

`buildozer.spec` برای pygame است. **Kivy لازم نیست.**

## سازگاری

| محیط | وضعیت |
|------|--------|
| Pydroid 3 + pygame | بله |
| APK با Buildozer | بله |
| PC | بله |
| موتور UI با Kivy | خیر — خالص Pygame |
