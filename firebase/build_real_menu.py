# -*- coding: utf-8 -*-
"""Build real Baladi Baladi menu seed from owner-provided menus."""
from __future__ import annotations

import json
from datetime import datetime, timezone
from pathlib import Path

NOW = datetime.now(timezone.utc).isoformat().replace("+00:00", "Z")
OUT = Path(__file__).with_name("real_menu_seed.json")

# Category images (durable Unsplash / food photography)
IMG = {
    "hummus": "https://images.unsplash.com/photo-1625944230946-1e8e6c8b1c3c?auto=format&fit=crop&w=800&q=80",
    "foul": "https://images.unsplash.com/photo-1604908176997-125f25cc6f3d?auto=format&fit=crop&w=800&q=80",
    "manaqeesh": "https://images.unsplash.com/photo-1565299624946-b28f40a0ae38?auto=format&fit=crop&w=800&q=80",
    "apps": "https://images.unsplash.com/photo-1525351484163-7529414344d8?auto=format&fit=crop&w=800&q=80",
    "falafel": "https://images.unsplash.com/photo-1593001874117-c99c800e3eb7?auto=format&fit=crop&w=800&q=80",
    "pizza": "https://images.unsplash.com/photo-1513104890138-7c749659a591?auto=format&fit=crop&w=800&q=80",
    "burger": "https://images.unsplash.com/photo-1568901346375-23c9450c58cd?auto=format&fit=crop&w=800&q=80",
    "sides": "https://images.unsplash.com/photo-1576107232684-1279f390859f?auto=format&fit=crop&w=800&q=80",
    "drinks": "https://images.unsplash.com/photo-1622483767020-3f66772971e0?auto=format&fit=crop&w=800&q=80",
    "hero": "https://images.unsplash.com/photo-1550547660-d9450f859349?auto=format&fit=crop&w=1600&q=80",
    "about": "https://images.unsplash.com/photo-1555939594-58d7cb561ad1?auto=format&fit=crop&w=1200&q=80",
}


def item(cat, name, price, desc="", *, meal=None, popular=False, recommended=False, image="", order=0):
    d = desc or ""
    if meal is not None:
        d = (d + ("\n" if d else "") + f"سندويش: {price:.2f} د.أ  |  وجبة: {meal:.2f} د.أ").strip()
    return {
        "category_id": cat,
        "name_ar": name,
        "description_ar": d,
        "price": float(price),
        "meal_price": float(meal) if meal is not None else None,
        "image_url": image,
        "is_popular": popular,
        "is_recommended": recommended,
        "is_available": True,
        "sort_order": order,
        "created_at": NOW,
        "updated_at": NOW,
    }


categories = {
    "cat-hummus": {
        "name_ar": "الحمص",
        "description_ar": "أصناف الحمص البلدي",
        "image_url": IMG["hummus"],
        "sort_order": 1,
        "is_active": True,
        "created_at": NOW,
        "updated_at": NOW,
    },
    "cat-foul": {
        "name_ar": "الفول",
        "description_ar": "فول أردني ومصري",
        "image_url": IMG["foul"],
        "sort_order": 2,
        "is_active": True,
        "created_at": NOW,
        "updated_at": NOW,
    },
    "cat-manaqeesh": {
        "name_ar": "المناقيش",
        "description_ar": "مناقيش طازجة من الفرن",
        "image_url": IMG["manaqeesh"],
        "sort_order": 3,
        "is_active": True,
        "created_at": NOW,
        "updated_at": NOW,
    },
    "cat-apps": {
        "name_ar": "الفتات والمقبلات",
        "description_ar": "فتات، قلايات، بيض، وفخارات",
        "image_url": IMG["apps"],
        "sort_order": 4,
        "is_active": True,
        "created_at": NOW,
        "updated_at": NOW,
    },
    "cat-falafel": {
        "name_ar": "الساندويشات والفلافل",
        "description_ar": "فلافل وساندويشات",
        "image_url": IMG["falafel"],
        "sort_order": 5,
        "is_active": True,
        "created_at": NOW,
        "updated_at": NOW,
    },
    "cat-pizza": {
        "name_ar": "البيتزا",
        "description_ar": "أسعار الوسط — الكبير +1.50 د.أ",
        "image_url": IMG["pizza"],
        "sort_order": 6,
        "is_active": True,
        "created_at": NOW,
        "updated_at": NOW,
    },
    "cat-burger": {
        "name_ar": "البرجر",
        "description_ar": "برجر بلدي — سندويش أو وجبة",
        "image_url": IMG["burger"],
        "sort_order": 7,
        "is_active": True,
        "created_at": NOW,
        "updated_at": NOW,
    },
    "cat-sides": {
        "name_ar": "المقبلات والإضافات",
        "description_ar": "مقبلات وإضافات مع البرجر",
        "image_url": IMG["sides"],
        "sort_order": 8,
        "is_active": True,
        "created_at": NOW,
        "updated_at": NOW,
    },
    "cat-drinks": {
        "name_ar": "المشروبات",
        "description_ar": "مشروبات ساخنة وباردة",
        "image_url": IMG["drinks"],
        "sort_order": 9,
        "is_active": True,
        "created_at": NOW,
        "updated_at": NOW,
    },
}

# Dine-in menu (قائمة الصالة) — prices from owner sheet
rows = []
n = 0

def add(cat, name, price, desc="", **kw):
    global n
    n += 1
    rows.append((f"item-{n:03d}", item(cat, name, price, desc, order=n, **kw)))


# الحمص
add("cat-hummus", "حمص", 1.00, popular=True)
add("cat-hummus", "بيروتي", 1.15)
add("cat-hummus", "مسبّحة", 1.15)
add("cat-hummus", "قدسية", 1.25, recommended=True)
add("cat-hummus", "شامية", 1.25)

# الفول
add("cat-foul", "فول أردني", 1.00, popular=True)
add("cat-foul", "فول مصري بالطحينة", 1.25)
add("cat-foul", "فول بالكشنة", 1.35)

# المناقيش
add("cat-manaqeesh", "زعتر بزيت الزيتون", 0.60, popular=True)
add("cat-manaqeesh", "جبنة بيضاء وزعتر", 0.85)
add("cat-manaqeesh", "حلوم", 1.15)
add("cat-manaqeesh", "مشكل جبن", 1.40, recommended=True)
add("cat-manaqeesh", "حلوم ودجاج رومي", 1.25)

# الفتات والمقبلات
add("cat-apps", "قلاية بندورة مع البيض (شكشوكة)", 2.00, popular=True)
add("cat-apps", "قلاية بندورة بزيت الزيتون والفلفل", 1.75)
add("cat-apps", "قلاية بندورة باللحم البلدي", 3.25, recommended=True)
add("cat-apps", "قلاية بيض مع البطاطا (مفركة)", 2.00)
add("cat-apps", "قلاية بيض بالفطر", 2.00)
add("cat-apps", "قلاية بيض باللحم البلدي", 3.25)
add("cat-apps", "بيض مسلوق بالسمنة البلدية", 1.50)
add("cat-apps", "بيض أومليت سادة", 1.50)
add("cat-apps", "بيض أومليت بالخضار", 1.75)
add("cat-apps", "بيض أومليت بالجبنة", 2.00)
add("cat-apps", "فخارة جبنة حلوم بالزيت / السمنة", 2.50)
add("cat-apps", "فخارة بيض بالسجق بالزيت / السمنة", 2.50)
add("cat-apps", "فخارة بيض بالبسطرمة بالزيت / السمنة", 2.75)
add("cat-apps", "بيض مسلوق بزيت الزيتون", 1.25)
add("cat-apps", "فتة بلدي باللحم والمكسرات", 3.00, popular=True, recommended=True)
add("cat-apps", "فتة بلدي بزيت الزيتون والمكسرات", 2.75)

# الساندويشات والفلافل
add("cat-falafel", "فلافل خبز لبناني", 0.65)
add("cat-falafel", "فلافل خبز عربي نصّين", 0.65)
add("cat-falafel", "فلافل خبز كعكة", 0.85, popular=True)
add("cat-falafel", "بطاطا خبز كعكة", 0.85)
add("cat-falafel", "فلافل (4 حبة)", 0.35)
add("cat-falafel", "فلافل محشي (1 حبة)", 0.35)
add(
    "cat-falafel",
    "صحن فلافل محشي (6 حبة)",
    1.75,
    "مع الخضار والمخلل وصوص طرطور وشطة",
    recommended=True,
)
add(
    "cat-falafel",
    "صحن فلافل (12 حبة)",
    1.50,
    "مع الخضار والطحينة",
    popular=True,
)

# البيتزا (وسط) — الكبير +1.50
add("cat-pizza", "مارغريتا", 3.50, "حجم وسط — الكبير +1.50 د.أ", popular=True)
add("cat-pizza", "بيبروني", 4.25, "حجم وسط — الكبير +1.50 د.أ")
add("cat-pizza", "دجاج رومي مع رانش وكريمة الفطر", 4.50, "حجم وسط — الكبير +1.50 د.أ", recommended=True)
add("cat-pizza", "دجاج مع صوص باربيكيو", 4.50, "حجم وسط — الكبير +1.50 د.أ")
add("cat-pizza", "خضار مع بابريكا وزيتون", 3.75, "حجم وسط — الكبير +1.50 د.أ")

# البرجر
add(
    "cat-burger",
    "برجر بلدي",
    3.00,
    "لحم بقر 150 غم، خس، بندورة، خيار مخلل، فلفل، بصل، أصابع موزاريلا محشية جبنة موزاريلا + فطر",
    meal=4.00,
    popular=True,
    recommended=True,
    image=IMG["burger"],
)
add(
    "cat-burger",
    "برجر كلاسيك",
    2.50,
    "لحم بقر 150 غم، خس، بندورة، خيار مخلل، بصل، جبنة شيدر",
    meal=3.50,
    popular=True,
    image=IMG["burger"],
)
add(
    "cat-burger",
    "برجر بيف بيكون",
    3.00,
    "لحم بقر 150 غم، خس، بندورة، خيار مخلل، بصل، بيكون بقري، جبنة شيدر",
    meal=3.75,
)
add(
    "cat-burger",
    "برجر دجاج مشوي",
    2.00,
    "صدر دجاج 150 غم، خس، خيار مخلل، بصل، جبنة شيدر",
    meal=3.25,
)
add(
    "cat-burger",
    "برجر باربيكيو مع فطر",
    2.75,
    "لحم بقر 150 غم، خس، بندورة، خيار مخلل، بصل، فطر، جبنة شيدر",
    meal=3.75,
)
add(
    "cat-burger",
    "وجبة أطفال",
    2.00,
    "لحم بقر أو دجاج، خس، خيار مخلل، بندورة، جبنة شيدر",
)
add(
    "cat-burger",
    "برجر كبير 250 غم",
    3.25,
    "خيار لمحبي البرجر الكبير — لحم 250 غم",
    meal=4.25,
    recommended=True,
)

# مقبلات وإضافات البرجر
add("cat-sides", "حلقات بصل", 1.25)
add("cat-sides", "أصابع موزاريلا", 1.50, popular=True)
add("cat-sides", "بطاطا كيرلي", 1.25)
add("cat-sides", "بطاطا ويدجز", 1.25)
add("cat-sides", "أجنحة دجاج", 2.25, recommended=True)
add("cat-sides", "بطاطا فرايز", 1.00, popular=True)

# المشروبات (merged dine-in + burger sheet)
add("cat-drinks", "شاي", 0.50)
add("cat-drinks", "شاي بالحليب", 0.65)
add("cat-drinks", "مشروبات غازية", 0.50, popular=True)
add("cat-drinks", "مياه معدنية", 0.35)
add("cat-drinks", "لبن عيران", 0.50)

menu_items = {k: v for k, v in rows}

site_settings = {
    "main": {
        "restaurant_name": "بلدي بلدي - برجر وفطور",
        "restaurant_name_en": "Baladi Baladi",
        "tagline": "طعم بلدي .. بمذاق ما بتنساه",
        "description": "أشهى أصناف الفطور والبرجر والبيتزا والفلافل، محضّرة بحب في قلب إربد — شارع البتراء",
        "hero_headline": "طعم بلدي بمذاق ما بتنساه",
        "hero_subtext": "فطور بلدي، برجر، بيتزا، وفلافل — قائمة الصالة وقسم البرجر في مكان واحد",
        "logo_url": "/brand-logo.svg",
        "hero_image_url": IMG["hero"],
        "about_image_url": IMG["about"],
        "phone": "0775051801",
        "address": "إربد / شارع البتراء, Irbid, Jordan",
        "maps_embed_url": "https://www.google.com/maps?q=32.5234797,35.901023&hl=ar&z=18&output=embed",
        "maps_link": "https://maps.app.goo.gl/KvMyLqQM7YbGLzeQ8",
        "facebook_url": "https://www.facebook.com/profile.php?id=61596672111492",
        "instagram_url": "https://www.instagram.com/baladibaldi_jo",
        "working_hours": {
            "السبت - الخميس": "10:00 ص – 12:00 ص",
            "الجمعة": "2:00 م – 12:00 ص",
        },
        "public_site_url": "https://baladi-site.onrender.com",
        "updated_at": NOW,
    }
}

advertisements = {
    "ad-burger": {
        "title_ar": "قسم البرجر",
        "description_ar": "برجر بلدي وكلاسيك وبيكون — سندويش أو وجبة",
        "image_url": IMG["burger"],
        "promo_price": 3.00,
        "discount_percent": None,
        "cta_text": "تصفّح البرجر",
        "cta_link": "/menu",
        "placement": "banner",
        "start_at": None,
        "end_at": None,
        "is_active": True,
        "sort_order": 1,
        "created_at": NOW,
        "updated_at": NOW,
    },
    "ad-fatteh": {
        "title_ar": "فتة بلدي",
        "description_ar": "فتة باللحم أو بزيت الزيتون مع المكسرات",
        "image_url": IMG["apps"],
        "promo_price": 3.00,
        "discount_percent": None,
        "cta_text": "استكشف المنيو",
        "cta_link": "/menu",
        "placement": "offers",
        "start_at": None,
        "end_at": None,
        "is_active": True,
        "sort_order": 1,
        "created_at": NOW,
        "updated_at": NOW,
    },
    "ad-pizza": {
        "title_ar": "بيتزا طازجة",
        "description_ar": "مارغريتا، بيبروني، دجاج باربيكيو والمزيد",
        "image_url": IMG["pizza"],
        "promo_price": 3.50,
        "discount_percent": None,
        "cta_text": "شاهد البيتزا",
        "cta_link": "/menu",
        "placement": "offers",
        "start_at": None,
        "end_at": None,
        "is_active": True,
        "sort_order": 2,
        "created_at": NOW,
        "updated_at": NOW,
    },
}

payload = {
    "site_settings": site_settings,
    "categories": categories,
    "menu_items": menu_items,
    "advertisements": advertisements,
}
OUT.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"Wrote {OUT.name}: {len(categories)} categories, {len(menu_items)} items, {len(advertisements)} ads")
