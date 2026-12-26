# فروشگاه جنگویی (Mehrshad-Django)

پروژه فروشگاه اینترنتی با جنگو (Django) برای درس دانشگاه. صفحه خانه با ردیف‌های اسلایدری محصول، لیست و جزئیات محصول، صفحه تماس با ما، فرم ثبت‌نام و پنل ادمین برای مدیریت محصولات.

## قابلیت‌ها

- **صفحه خانه:** نمایش محصولات در سه ردیف اسلایدری (همه محصولات، ارزان‌ترین‌ها، جدیدترین‌ها)
- **کاتالوگ محصولات:** واکشی همه محصولات از دیتابیس و نمایش در قالب card list
- **صفحه تک‌محصول:** واکشی اطلاعات محصول با شناسه id خاص و نمایش جزئیات آن
- **لایک محصول:** ثبت لایک کاربر برای محصول و نمایش لیست محصولات لایک‌شده
- **سبد خرید:** افزودن محصول به سبد خرید کاربر و نمایش لیست سبد با جمع کل
- **کامنت روی محصول:** ثبت کامنت کاربر روی محصول و نمایش لیست کامنت‌ها
- **تماس با ما:** ثبت پیام جدید در جدول `contact` دیتابیس
- **ثبت‌نام:** ساخت کاربر عادی جدید در جدول `user` دیتابیس (با نام، نام خانوادگی و ایمیل)
- **پنل ادمین:** درج، ویرایش و حذف محصول در جدول `product` از طریق پنل مدیریت جنگو

## چیزهایی که نیاز دارد

- **Python** نسخه 3.12 یا بالاتر
- **MySQL یا MariaDB** (مثلاً با XAMPP) و یک دیتابیس به نام `marshal_db`
- پکیج‌های پایتون زیر (داخل فایل `requirements.txt` هم هست):

```text
Django==5.0.14
pymysql==1.1.1
Pillow>=13.0.0
```

## چیزهایی که نیاز ندارد

- Node.js و npm لازم نیست؛ فرانت‌اند با قالب‌های خود جنگو و فایل‌های استاتیک داخل پروژه ساخته شده است.
- Redis، Celery، Docker و هیچ سرویس جانبی دیگری لازم نیست.
- PostgreSQL لازم نیست؛ دیتابیس پروژه MySQL است.
- هیچ کلید API یا حساب خارجی لازم نیست.
- هنگام اجرا به اینترنت نیاز ندارد؛ کتابخانه‌های MDUI و Swiper داخل پوشه `static` پروژه قرار دارند.

## اجرای پروژه از صفر تا صد

اول MySQL را روشن کنید (مثلاً از XAMPP) و دیتابیس را بسازید:

```sql
CREATE DATABASE marshal_db CHARACTER SET utf8mb4;
```

بعد در پوشه پروژه:

```powershell
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install -r requirements.txt
python manage.py migrate
python manage.py createsuperuser
python manage.py runserver
```

اگر فعال‌سازی venv خطای دسترسی داد، اول این دستور را بزنید و بعد دوباره فعالش کنید:

```powershell
Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser -Force
```

## آدرس صفحه‌ها

| صفحه | آدرس |
|---|---|
| خانه | `http://127.0.0.1:8000/` |
| محصولات | `http://127.0.0.1:8000/products/` |
| محصولات لایک‌شده | `http://127.0.0.1:8000/products/like/` |
| کامنت‌های من | `http://127.0.0.1:8000/products/comment/` |
| سبد خرید | `http://127.0.0.1:8000/order/cart/` |
| تماس با ما و ثبت‌نام | `http://127.0.0.1:8000/contact/` |
| پنل ادمین | `http://127.0.0.1:8000/admin/` |

محصول‌ها از پنل ادمین اضافه می‌شوند؛ تا وقتی محصولی ثبت نشده باشد، صفحه خانه و لیست محصولات خالی‌اند.

## ساختار پروژه

- `marshal_site/` — تنظیمات اصلی پروژه (settings، urls)
- `contact/` — اپ تماس با ما و ثبت‌نام (مدل `ContactMessage`، فرم ثبت‌نام)
- `products/` — اپ محصولات (مدل‌های `Product`، `Like` و `Comment`، لیست و جزئیات، ثبت در ادمین)
- `order/` — اپ سفارش (مدل `CartItem` سبد خرید)
- `static/` — فایل‌های CSS و JavaScript
- `media/` — عکس‌های آپلودشده محصولات

## تاریخچه نسخه‌ها

### نسخه ۱ (v1.0)

اسکلت اولیه پروژه: ساختار اصلی جنگو (`marshal_site` با تنظیمات و آدرس‌ها) و قالب صفحه تماس با ما. در این نسخه هنوز اپ‌ها و جدول‌های دیتابیس ساخته نشده بودند و صفحه‌ها فقط ظاهر داشتند.

### نسخه ۲ (v2.0)

تکمیل قابلیت درج در دیتابیس در اپ مناسب هر صفحه:

- **صفحه تماس با ما** (اپ `contact`): افزودن پیام جدید در جدول `contact`
- **فرم ثبت‌نام** (اپ `contact`): افزودن کاربر عادی به جدول موجود `user`
- **جدول محصول** (اپ `products`): توانایی درج محصول جدید در جدول `product` در پنل ادمین

به‌همراه صفحه خانه با ردیف‌های اسلایدری محصول، لیست و جزئیات محصول، فایل `requirements.txt` و همین راهنما.

### نسخه ۳ (v3.0)

تکمیل قابلیت واکشی اطلاعات از دیتابیس و نمایش آن در اپ `products`:

- **صفحه کاتالوگ محصولات** (`/products/`): واکشی همه محصولات از جدول `product` و نمایش در قالب card list؛ هر کارت به صفحه همان محصول لینک دارد و اگر محصولی نباشد پیام خالی بودن نمایش داده می‌شود.
- **صفحه تک‌محصول** (`/products/<id>/`): واکشی اطلاعات محصول با شناسه id خاص و نمایش نام، قیمت، موجودی، کد انبار، توضیحات و عکس آن؛ برای id ناموجود صفحه 404 نمایش داده می‌شود.

### نسخه ۴ (v4.0)

سبد خرید، لایک و کامنت؛ برای هر مورد عملیات درج و نمایش لیست با مدل جداگانه انجام می‌شود و تصمیم کاربر با فرم POST به دیتابیس بک‌اند منتقل می‌شود:

- **لایک محصول** (مدل `Like` در اپ `products`): درج لایک با مسیر `/products/like/<id>/` و نمایش لیست محصولات لایک‌شده کاربر در `/products/like/`
- **سبد خرید** (مدل `CartItem` در اپ `order`): درج محصول در سبد با مسیر `/order/cart/<id>/` و نمایش لیست سبد خرید در `/order/cart/`؛ افزودن دوباره همان محصول تعدادش را زیاد می‌کند.
- **کامنت روی محصول** (مدل `Comment` در اپ `products`): درج کامنت با مسیر `/products/comment/<id>/` و نمایش لیست کامنت‌ها زیر همان محصول و در صفحه کامنت‌های من `/products/comment/`

برای این سه قابلیت کاربر باید وارد حسابش شده باشد؛ فرم ورود (نام کاربری یا ایمیل و رمز عبور) و خروج هم در همین نسخه کامل شد.

نمودار ERD این بخش:

```mermaid
erDiagram
    auth_user ||--o{ products_like : "likes"
    products_product ||--o{ products_like : "is liked"
    auth_user ||--o{ order_cartitem : "has in cart"
    products_product ||--o{ order_cartitem : "is in cart"
    auth_user ||--o{ products_comment : "writes"
    products_product ||--o{ products_comment : "has comments"

    auth_user {
        int id PK
        string username
        string email
        string password
        string first_name
        string last_name
    }
    products_product {
        int id PK
        string name
        decimal price
        int stock
        string code
        text description
        string image
    }
    products_like {
        int id PK
        int user_id FK
        int product_id FK
        datetime created_at
    }
    order_cartitem {
        int id PK
        int user_id FK
        int product_id FK
        int quantity
        datetime created_at
    }
    products_comment {
        int id PK
        int user_id FK
        int product_id FK
        text text
        datetime created_at
    }
```

### نسخه‌های بعدی

نسخه‌های بعدی پروژه به‌ترتیب روی همین ریپو منتشر می‌شوند و قابلیت‌های هر نسخه در همین بخش نوشته خواهد شد.
