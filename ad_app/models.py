from django.db import models
from account_app.models import User
from multiselectfield import MultiSelectField
import uuid
from django.utils import timezone
from django.utils.text import slugify



class Category(models.Model):
    title = models.CharField(max_length=100, verbose_name="عنوان")
    parent = models.ForeignKey("self", on_delete=models.CASCADE, null=True, blank=True, related_name="category")

    class Meta:
        verbose_name = "دسته بندی"
        verbose_name_plural = "دسته بندی ها"


    def __str__(self):
        return self.title
    

class Color(models.Model):
    title = models.CharField(max_length=100, verbose_name="عنوان")
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "رنگ"
        verbose_name_plural = "رنگ ها"

    def __str__(self):
        return self.title



class Gens(models.Model):
    title = models.CharField(max_length=100, verbose_name="عنوان")
    created = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = "جنس"
        verbose_name_plural = "جنس"

    def __str__(self):
        return self.title




def ad_uploaded_path_file(instance, filename):
    return f"ads/{instance.uuid}/{filename}"



FUEL_TYPE_CHOICES = [
    ('گاز', 'گاز'),
    ('بنزین', 'بنزین'),
    ('دوگانه', 'دوگانه'),
]

GEARBOX_CHOICES = [
    ('دنده ای', 'دنده ای'),
    ('اتوماتیک', 'اتوماتیک'),
]

IS_EXCHANGE_CHOICES = [
    ('بله', 'بله'),
    ('خیر', 'خیر'),
]

STATUS_CHOICES = [
    ('استوک', 'استوک'),
    ('درحد نو', 'درحد نو'),
    ('نو', 'نو'),
]

RELATED_VECHILE_CHOICES = [
    ("خودرو سواری و وانت", "خودرو سواری و وانت"),
    ("موتور سیکلت", "موتور سیکلت"),
    ("قطعات یدکی", "قطعات یدکی"),
]


HISTORY_CHOICES = [(f"{i+1} سال", f"{i+1} سال") for i in range(10)]

TYPE_JOB_CHOICES = [
    ('تمام وقت', 'تمام وقت'),
    ('پاره وقت', 'پاره وقت'),
    ('پیمان کاری / پروژه ای', 'پیمان کاری / پروژه ای'),
    ('کار آموزی', 'کار آموزی'),
]

PAY_JOB_CHOICES = [
    ('ماهانه', 'ماهانه'),
    ('روزانه', 'روزانه'),
    ('ساعتی', 'ساعتی'),
    ('پورسانتی / درصدی', 'پورسانتی / درصدی'),
    ('توافقی', 'توافقی'),
]

BIMEH_CHOICES = [
    ('دارد', 'دارد'),
    ('ندارد', 'ندارد'),
]

STATUS_MILITARY_CHOICES = [
    ('فرقی ندارد', 'فرقی ندارد'),
    ('اتمام یا معافیت الزامی است', 'اتمام یا معافیت الزامی است'),
]

GENDER_CHOICES = [
    ('مردانه', 'مردانه'),
    ('زنانه', 'زنانه'),
    ('اسپرت', 'اسپرت'),
]


class Ad(models.Model):
    slug = models.SlugField(null=True, blank=True)
    uuid = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="ads", verbose_name="کاربر")
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="ads", verbose_name="دسته بندی")
    title = models.CharField(max_length=150, verbose_name="عنوان")
    body = models.TextField(verbose_name="توضیح")
    address = models.CharField(max_length=250, verbose_name="آدرس")
    created = models.DateTimeField(auto_now_add=True)
    updated = models.DateTimeField(auto_now=True)
    salary = models.PositiveBigIntegerField(null=True, blank=True, verbose_name="حقوق")
    price = models.PositiveBigIntegerField(null=True, blank=True, verbose_name="قیمت")
    price_all = models.PositiveBigIntegerField(null=True, blank=True, verbose_name="قیمت کل")
    price_per_metr = models.PositiveBigIntegerField(null=True, blank=True, verbose_name="قیمت هر متر")
    color = models.ForeignKey(Color, on_delete=models.CASCADE, null=True, blank=True, verbose_name="رنگ")
    model = models.IntegerField(null=True, blank=True, verbose_name="مدل (سال تولید)")
    used = models.BigIntegerField(null=True, blank=True, verbose_name="کارکرد")
    fuel_type = models.CharField(max_length=30, choices=FUEL_TYPE_CHOICES, null=True, blank=True, verbose_name="نوع سوخت")
    gearbox = models.CharField(max_length=30, choices=GEARBOX_CHOICES, null=True, blank=True, verbose_name="گیربکس")
    is_exchange = models.CharField(max_length=10, choices=IS_EXCHANGE_CHOICES, null=True, blank=True, verbose_name="مایل به معاوضه")
    status = models.CharField(max_length=30, choices=STATUS_CHOICES, null=True, blank=True, verbose_name="وضعیت")
    related_vechile = models.CharField(max_length=50, choices=RELATED_VECHILE_CHOICES, null=True, blank=True, verbose_name="نوع وسیله نقلیه مرتبط")
    metr = models.IntegerField(null=True, blank=True, verbose_name="متر")
    year_created = models.IntegerField(null=True, blank=True, verbose_name="سال ساخت")
    rooms = models.IntegerField(null=True, blank=True, verbose_name="اتاق")
    floor = models.IntegerField(null=True, blank=True, verbose_name="طبقه")
    deposit = models.PositiveBigIntegerField(null=True, blank=True, verbose_name="ودیعه")
    month_rent = models.PositiveBigIntegerField(null=True, blank=True, verbose_name="اجاره ماهانه")
    history = models.CharField(max_length=50, null=True, blank=True, choices=HISTORY_CHOICES, verbose_name="سابقه مورد نیاز")
    type_job = models.CharField(max_length=30, null=True, blank=True, choices=TYPE_JOB_CHOICES, verbose_name="نوع همکاری")
    pay_job = models.CharField(max_length=30, null=True, blank=True, choices=PAY_JOB_CHOICES, verbose_name="شیوه پرداخت")
    bimeh = models.CharField(max_length=10, null=True, blank=True, choices=BIMEH_CHOICES, verbose_name="بیمه")
    status_military = models.CharField(max_length=50, null=True, blank=True, choices=STATUS_MILITARY_CHOICES, verbose_name="وضعیت سربازی")
    gender = models.CharField(max_length=30, null=True, blank=True, choices=GENDER_CHOICES, verbose_name="زنانه / مردانه")
    gens = models.ForeignKey(Gens, on_delete=models.SET_NULL, null=True, blank=True, verbose_name="جنس")
    image1 = models.ImageField(verbose_name="عکس 1", upload_to=ad_uploaded_path_file)
    image2 = models.ImageField(verbose_name="عکس 2", null=True, blank=True, upload_to=ad_uploaded_path_file)
    image3 = models.ImageField(verbose_name="عکس 3", null=True, blank=True, upload_to=ad_uploaded_path_file)
    
    @property
    def time_ago(self):
        diff = timezone.now() - self.updated

        if diff.days >= 30:
            months = diff.days // 30
            return f"{months} ماه پیش"

        if diff.days >= 7:
            weeks = diff.days // 7
            return f"{weeks} هفته پیش"
        
        if diff.days > 0:
            return f"{diff.days} روز پیش"

        hours = diff.seconds // 3600
        if hours > 0:
            return f"{hours} ساعت پیش"

        minutes = diff.seconds // 60
        if minutes > 0:
            return f"{minutes} دقیقه پیش"

        return "لحظاتی پیش"

    def get_dynamic_fields(self, field_list):
        result = []

        PRICE_FIELDS = [
            "salary",
            "price",
            "price_all",
            "price_per_metr",
            "deposit",
            "month_rent",
        ]

        COMMA_FIELDS = [
            "used",
        ]

        for field in field_list:
            if field in PRICE_FIELDS:
                value = f"{getattr(self, field):,} تومان"
            elif field in COMMA_FIELDS:
                value = f"{getattr(self, field):,}"
            else:
                value = getattr(self, field)
            result.append({
                "label": self._meta.get_field(field).verbose_name,
                "value": value
            })

        return result

    class Meta:
        verbose_name = "آگهی"
        verbose_name_plural = "آگهی ها"
    
    def __str__(self):
        return f"{self.title} -- {self.body[:30]}"
    
    def save(self, *args, **kwargs):
        self.slug = slugify(self.title, allow_unicode=True)
        return super().save(*args, **kwargs)



AD_FIELDS_LIST = []

not_fields = ["id", "uuid", "user", "category", "title", "body", "address", "image1", "image2", "image3", "created", "updated"]
fields = Ad._meta.fields

for field in fields:
    f = (field.name, field.verbose_name)
    if field.name not in not_fields:
        AD_FIELDS_LIST.append(f)


class Type(models.Model):
    category = models.ManyToManyField(Category, verbose_name="دسته بندی")
    field_list = MultiSelectField(choices=AD_FIELDS_LIST, verbose_name="لیست فیلدها")

    class Meta:
        verbose_name = "لیست نوع فیلد"
        verbose_name_plural = "لیست نوع فیلد ها"

    def __str__(self):
        return " --- ".join(c.title for c in self.category.all())
    


class Message(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="message", verbose_name="کاربر")
    email = models.EmailField(verbose_name="ایمیل")
    text = models.TextField(verbose_name="پیام")
    created = models.DateTimeField(auto_now_add=True, verbose_name="زمان ارسال پیام")

    class Meta:
        verbose_name = "پیام"
        verbose_name_plural = "پیام ها"

    def __str__(self):
        return f"{self.user.phone} -- {self.text[:30]}"