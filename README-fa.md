# شروع بک‌اند مستقل Ophis

این بسته، اسکلت اولیهٔ مرحلهٔ دوم Ophis است. رابط HTML فعلی تغییر داده نشده است.
مرورگر فقط با بک‌اند Ophis ارتباط می‌گیرد و کلید GapGPT فقط روی سرور نگهداری می‌شود.

## معماری

`Ophis Frontend → Ophis Backend (FastAPI) → GapGPT API → gpt-6-luna`

طبق مستندات API ارسالی شما، تنظیمات پیش‌فرض این پروژه چنین است:

- Base URL: `https://api.gapgpt.ir/v1`
- Model: `gpt-6-luna`
- Chat endpoint در SDK: `chat.completions`
- Streaming: فعال

## ۱. پیش‌نیاز

Python نسخهٔ 3.10 یا جدیدتر نصب باشد.

## ۲. اجرای بک‌اند در ویندوز

در پوشهٔ `backend` ترمینال باز کنید و اجرا کنید:

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
Copy-Item .env.example .env
```

فایل `backend/.env` را باز کنید و مقدار `GAPGPT_API_KEY` را با کلید API خودتان جایگزین کنید.
کلید را در فایل HTML، JavaScript، گیت‌هاب یا چت قرار ندهید.

سپس:

```powershell
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

## ۳. اجرای بک‌اند در macOS / Linux

```bash
cd backend
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

فایل `.env` را ویرایش و کلید API را فقط در همان فایل محلی وارد کنید. سپس:

```bash
uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

## ۴. بررسی روشن‌بودن سرور

این نشانی را در مرورگر باز کنید:

`http://127.0.0.1:8000/health`

باید پاسخ مشابه زیر دریافت شود:

```json
{"status":"ok","service":"ophis-backend"}
```

مستندات تعاملی API بک‌اند:

`http://127.0.0.1:8000/docs`

## ۵. اتصال رابط کاربری

فایل `frontend-adapter/ophis-api.js` نمونهٔ اتصال فرانت‌اند به بک‌اند است.
این فایل فقط پیام‌ها را به `http://localhost:8000/api/chat` می‌فرستد و پاسخ استریم‌شده را
به شکل تکه‌های متنی تحویل می‌دهد. هنوز به HTML فعلی متصل نشده تا طراحی و فایل اصلی
بدون اجازهٔ شما تغییر نکند.

نمونهٔ استفاده:

```javascript
import { sendOphisMessage } from "./ophis-api.js";

let answer = "";
await sendOphisMessage(
  [{ role: "user", content: "سلام Ophis" }],
  (token) => {
    answer += token;
    console.log(answer); // در UI خودتان نمایش دهید
  }
);
```

## نکات مهم امنیتی و استقرار

- فایل واقعی `.env` محرمانه است و نباید منتشر یا ارسال شود.
- سرور توسعه را با `--reload` و `127.0.0.1` اجرا کنید؛ این حالت برای انتشار عمومی نیست.
- قبل از استقرار، HTTPS، دامنهٔ دقیق در `CORS_ORIGINS`، محدودیت نرخ درخواست،
  احراز هویت کاربران، ثبت امن رخدادها و مدیریت هزینه/سهمیه باید اضافه شود.
- CORS به‌تنهایی ابزار احراز هویت یا محافظت از API نیست.
- موفقیت اتصال هنوز اثبات نشده است؛ باید با کلید API معتبر و دسترسی API حساب GapGPT آزمایش شود.
- مدل `gpt-6-luna` در این پروژه از مسیر Chat Completions استفاده می‌کند، مطابق صفحهٔ مستندات ارسالی.
