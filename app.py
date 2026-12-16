
import streamlit as st
import requests
import json
import random
import calendar

from pathlib import Path
from datetime import date, timedelta
from nasa_api import get_apod


# ---------------- TRANSLATIONS ----------------

LANGUAGES = ["en", "tr", "ar"]

LANGUAGE_CODES = {
    "en": "EN",
    "tr": "TR",
    "ar": "AR",
}

MONTHS = {
    "en": [
        "January", "February", "March", "April", "May", "June",
        "July", "August", "September", "October", "November", "December"
    ],
    "tr": [
        "Ocak", "Şubat", "Mart", "Nisan", "Mayıs", "Haziran",
        "Temmuz", "Ağustos", "Eylül", "Ekim", "Kasım", "Aralık"
    ],
    "ar": [
        "يناير", "فبراير", "مارس", "أبريل", "مايو", "يونيو",
        "يوليو", "أغسطس", "سبتمبر", "أكتوبر", "نوفمبر", "ديسمبر"
    ],
}

TRANSLATIONS = {
    "en": {
        "page_title": "Space Diary | Explore the Universe",
        "language": "Language",
        "connecting_nasa": "Connecting to NASA...",
        "brand_tagline": "YOUR WINDOW TO THE UNIVERSE",
        "sidebar_explore": "### 🚀 Explore",
        "sidebar_choose_date": "### 📅 Choose a date",
        "year": "Year",
        "month": "Month",
        "day": "Day",
        "explore_this_day": "Explore this day",
        "nasa_api_error": "NASA API error",
        "random_discovery": "🎲 Random discovery",
        "no_image_found": "No image could be found. Try again.",
        "your_favorites": "### ♡ Your favorites",
        "favorites_empty": "Your collection is empty.",
        "saved_discoveries": "{count} saved discoveries",
        "open": "Open",
        "remove": "Remove",
        "powered_by_nasa_apod": "DATA POWERED BY NASA APOD",
        "python_project": "Space Diary · Python Project",
        "hero_eyebrow": "ASTRONOMY · DISCOVERY · EXPLORATION",
        "hero_title": "Explore the <span>Universe.</span>",
        "hero_subtitle": (
            "Every day, a new window into the cosmos. "
            "Discover breathtaking images and stories "
            "from NASA's Astronomy Picture of the Day."
        ),
        "previous_day": "← Previous day",
        "next_day": "Next day →",
        "not_an_image": (
            "This day's APOD is not an image. "
            "Check the original NASA page."
        ),
        "open_nasa_media": "Open NASA media",
        "today_in_space": "TODAY IN SPACE",
        "untitled": "Untitled",
        "observation_date": "OBSERVATION DATE",
        "media_type": "MEDIA TYPE",
        "media_image": "Image",
        "media_video": "Video",
        "media_unknown": "Unknown",
        "saved": "♥ Saved",
        "favorite": "♡ Favorite",
        "download": "↓ Download",
        "download_unavailable": "Image download unavailable.",
        "view_on_nasa": "View on NASA ↗",
        "story_behind": "### ✦ The story behind the image",
        "no_description": "No description available.",
        "nasa_load_error": "NASA data could not be loaded.",
        "footer_keep_looking": "KEEP LOOKING UP",
        "footer_powered": "SPACE DIARY · POWERED BY NASA",
    },
    "tr": {
        "page_title": "Space Diary | Evreni Keşfet",
        "language": "Dil",
        "connecting_nasa": "NASA'ya bağlanılıyor...",
        "brand_tagline": "EVRENE AÇILAN PENCEREN",
        "sidebar_explore": "### 🚀 Keşfet",
        "sidebar_choose_date": "### 📅 Bir tarih seç",
        "year": "Yıl",
        "month": "Ay",
        "day": "Gün",
        "explore_this_day": "Bu günü keşfet",
        "nasa_api_error": "NASA API hatası",
        "random_discovery": "🎲 Rastgele keşif",
        "no_image_found": "Görsel bulunamadı. Tekrar deneyin.",
        "your_favorites": "### ♡ Favorileriniz",
        "favorites_empty": "Koleksiyonunuz boş.",
        "saved_discoveries": "{count} kayıtlı keşif",
        "open": "Aç",
        "remove": "Kaldır",
        "powered_by_nasa_apod": "VERİLER NASA APOD TARAFINDAN SAĞLANIR",
        "python_project": "Space Diary · Python Projesi",
        "hero_eyebrow": "ASTRONOMİ · KEŞİF · ARAŞTIRMA",
        "hero_title": "Evreni <span>Keşfet.</span>",
        "hero_subtitle": (
            "Her gün kozmosa açılan yeni bir pencere. "
            "NASA'nın Günün Astronomi Fotoğrafı'ndan "
            "büyüleyici görseller ve hikâyeler keşfedin."
        ),
        "previous_day": "← Önceki gün",
        "next_day": "Sonraki gün →",
        "not_an_image": (
            "Bu günün APOD içeriği bir görsel değil. "
            "Orijinal NASA sayfasını kontrol edin."
        ),
        "open_nasa_media": "NASA medyasını aç",
        "today_in_space": "UZAYDA BUGÜN",
        "untitled": "Başlıksız",
        "observation_date": "GÖZLEM TARİHİ",
        "media_type": "MEDYA TÜRÜ",
        "media_image": "Görsel",
        "media_video": "Video",
        "media_unknown": "Bilinmiyor",
        "saved": "♥ Kaydedildi",
        "favorite": "♡ Favori",
        "download": "↓ İndir",
        "download_unavailable": "Görsel indirilemiyor.",
        "view_on_nasa": "NASA'da görüntüle ↗",
        "story_behind": "### ✦ Görselin arkasındaki hikâye",
        "no_description": "Açıklama mevcut değil.",
        "nasa_load_error": "NASA verileri yüklenemedi.",
        "footer_keep_looking": "GÖZÜNÜZ YUKARIDA OLSUN",
        "footer_powered": "SPACE DIARY · NASA DESTEĞİYLE",
    },
    "ar": {
        "page_title": "Space Diary | استكشف الكون",
        "language": "اللغة",
        "connecting_nasa": "جارٍ الاتصال بناسا...",
        "brand_tagline": "نافذتك إلى الكون",
        "sidebar_explore": "### 🚀 استكشف",
        "sidebar_choose_date": "### 📅 اختر تاريخًا",
        "year": "السنة",
        "month": "الشهر",
        "day": "اليوم",
        "explore_this_day": "استكشف هذا اليوم",
        "nasa_api_error": "خطأ في NASA API",
        "random_discovery": "🎲 اكتشاف عشوائي",
        "no_image_found": "لم يتم العثور على صورة. حاول مرة أخرى.",
        "your_favorites": "### ♡ مفضلاتك",
        "favorites_empty": "مجموعتك فارغة.",
        "saved_discoveries": "{count} اكتشافات محفوظة",
        "open": "فتح",
        "remove": "إزالة",
        "powered_by_nasa_apod": "البيانات مقدمة من NASA APOD",
        "python_project": "Space Diary · مشروع بايثون",
        "hero_eyebrow": "علم الفلك · الاكتشاف · الاستكشاف",
        "hero_title": "استكشف <span>الكون.</span>",
        "hero_subtitle": (
            "كل يوم، نافذة جديدة على الكون. "
            "اكتشف صورًا وقصصًا مذهلة من صورة اليوم "
            "الفلكية التابعة لناسا."
        ),
        "previous_day": "← اليوم السابق",
        "next_day": "اليوم التالي →",
        "not_an_image": (
            "صورة اليوم الفلكية ليست صورة. "
            "تحقق من صفحة NASA الأصلية."
        ),
        "open_nasa_media": "افتح وسائط NASA",
        "today_in_space": "اليوم في الفضاء",
        "untitled": "بدون عنوان",
        "observation_date": "تاريخ المشاهدة",
        "media_type": "نوع الوسائط",
        "media_image": "صورة",
        "media_video": "فيديو",
        "media_unknown": "غير معروف",
        "saved": "♥ محفوظ",
        "favorite": "♡ مفضلة",
        "download": "↓ تنزيل",
        "download_unavailable": "تنزيل الصورة غير متاح.",
        "view_on_nasa": "عرض على NASA ↗",
        "story_behind": "### ✦ القصة وراء الصورة",
        "no_description": "لا يوجد وصف متاح.",
        "nasa_load_error": "تعذر تحميل بيانات NASA.",
        "footer_keep_looking": "واصل النظر إلى الأعلى",
        "footer_powered": "SPACE DIARY · مدعوم من NASA",
    },
}


if "language" not in st.session_state:
    st.session_state.language = "en"

if "language_selector" not in st.session_state:
    st.session_state.language_selector = st.session_state.language


def t(key, **kwargs):
    lang = st.session_state.get("language", "en")
    text = TRANSLATIONS.get(lang, {}).get(key)
    if text is None:
        text = TRANSLATIONS["en"].get(key, key)
    if kwargs:
        text = text.format(**kwargs)
    return text


def _on_language_change():
    selected = st.session_state.language_selector
    if selected:
        st.session_state.language = selected
    else:
        st.session_state.language_selector = st.session_state.language


def media_type_label(media_type):
    key = (media_type or "").lower()
    if key == "image":
        return t("media_image")
    if key == "video":
        return t("media_video")
    if not media_type:
        return t("media_unknown")
    return media_type.capitalize()


# ---------------- CONFIG ----------------

st.set_page_config(
    page_title=t("page_title"),
    page_icon="🌌",
    layout="wide",
    initial_sidebar_state="expanded"
)

START_DATE = date(1995, 6, 16)
FAVORITES_FILE = Path("favorites.json")


# ---------------- STYLE ----------------

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Space+Grotesk:wght@400;500;600;700&display=swap');

.stApp {
    background:
        radial-gradient(ellipse at 15% 0%, #192342 0%, transparent 40%),
        #080D19;
    color: #F1F5F9;
    font-family: 'DM Sans', sans-serif;
}

header[data-testid="stHeader"] {
    background: transparent;
}

.block-container {
    max-width: 1250px;
    padding-top: 2rem;
    padding-bottom: 4rem;
}

h1, h2, h3 {
    font-family: 'Space Grotesk', sans-serif !important;
    color: #F8FAFC !important;
}

p, label {
    color: #B7C3D6;
}

.hero {
    padding: 30px 0 20px 0;
}

.eyebrow {
    color: #8D9FC4;
    font-size: 12px;
    letter-spacing: 3px;
    font-weight: 700;
}

.hero-title {
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(38px, 6vw, 65px);
    font-weight: 700;
    line-height: 1.1;
    color: #FFFFFF;
    margin: 12px 0;
}

.hero-title span {
    color: #91A9FF;
}

.hero-subtitle {
    font-size: 16px;
    color: #9BAAC3;
    max-width: 580px;
    line-height: 1.7;
}

.section-label {
    color: #8DA5D9;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 12px;
}

.info-card {
    background: linear-gradient(145deg, #17233B, #10192B);
    border: 1px solid #293955;
    border-radius: 14px;
    padding: 18px;
    min-height: 95px;
}

.info-value {
    font-size: 21px;
    color: #FFFFFF;
    font-weight: 700;
    margin-top: 7px;
}

.info-caption {
    font-size: 11px;
    color: #8293B2;
    letter-spacing: 1px;
}

.description-card {
    background: #111B2D;
    border: 1px solid #253550;
    border-radius: 15px;
    padding: 24px;
    line-height: 1.9;
    color: #C4D0E2;
}

.stButton > button {
    border-radius: 9px;
    border: 1px solid #354766;
    background: #17243C;
    color: #E8EEFF;
    font-weight: 600;
    min-height: 42px;
    transition: all .2s ease;
}

.stButton > button:hover {
    background: #273C64;
    border-color: #91A9FF;
    color: white;
}

.stButton > button[kind="primary"] {
    background: #7189E8;
    color: white;
    border: none;
}

.stButton > button[kind="primary"]:hover {
    background: #879CF5;
}

div[data-testid="stImage"] img {
    border-radius: 15px;
}

div[data-testid="stSidebar"] {
    background: #0D1525;
    border-right: 1px solid #24334D;
}

hr {
    border-color: #293955;
}

.stDateInput input {
    background: #17243C;
    color: white;
}

footer {
    visibility: hidden;
}

/* Language selector - top right corner */
div.st-key-lang_selector {
    position: fixed;
    top: 4rem;
    right: 1.5rem;
    width: 215px;
    z-index: 1000000;
    background: rgba(13, 21, 37, 0.92);
    border: 1px solid #24334D;
    border-radius: 12px;
    padding: 6px 10px;
    backdrop-filter: blur(8px);
}

div.st-key-lang_selector div[data-testid="stButtonGroup"] {
    gap: 4px;
}

div.st-key-lang_selector div[data-testid="stButtonGroup"] button {
    background: #17243C;
    border: 1px solid #354766;
    color: #B7C3D6;
    padding: 4px 8px;
    min-height: 32px;
    border-radius: 8px;
    font-size: 12px;
    font-weight: 700;
}

div.st-key-lang_selector div[data-testid="stButtonGroup"] button p {
    font-size: 12px;
    font-weight: 700;
    margin: 0;
}

div.st-key-lang_selector div[data-testid="stButtonGroup"] button[kind="segmented_controlActive"],
div.st-key-lang_selector div[data-testid="stButtonGroup"] button[aria-checked="true"] {
    background: #7189E8;
    border-color: #7189E8;
    color: #FFFFFF;
}
</style>
""", unsafe_allow_html=True)

# ---------------- LANGUAGE SELECTOR ----------------

with st.container(key="lang_selector"):
    globe_col, select_col = st.columns([1, 5], vertical_alignment="center")
    with globe_col:
        st.markdown(
            "<div style='font-size:21px;line-height:1;text-align:justify; margin-bottom:15px'> 🌐 </div>",
            unsafe_allow_html=True
        )
    with select_col:
        st.segmented_control(
            t("language"),
            options=LANGUAGES,
            format_func=lambda code: LANGUAGE_CODES[code],
            key="language_selector",
            label_visibility="collapsed",
            selection_mode="single",
            required=True,
            on_change=_on_language_change,
            width="stretch"
        )

if st.session_state.language == "ar":
    st.markdown("""
    <style>
    section[data-testid="stMain"], section.main,
    section[data-testid="stSidebar"] {
        direction: rtl;
    }
    .stApp p, .stApp label, .stApp h1, .stApp h2, .stApp h3,
    .stApp .hero-subtitle, .stApp .description-card {
        font-family: 'DM Sans', Tahoma, 'Segoe UI', Arial, sans-serif;
    }
    div.st-key-lang_selector {
        direction: ltr;
    }
    </style>
    """, unsafe_allow_html=True)


# ---------------- FAVORITES ----------------

def load_favorites():
    if FAVORITES_FILE.exists():
        try:
            return json.loads(FAVORITES_FILE.read_text(encoding="utf-8"))
        except (json.JSONDecodeError, OSError):
            return []
    return []


def save_favorites(items):
    FAVORITES_FILE.write_text(
        json.dumps(items, ensure_ascii=False, indent=4),
        encoding="utf-8"
    )


def is_favorite(item_date):
    return any(
        item["date"] == item_date
        for item in load_favorites()
    )


def add_favorite(item):
    favorites = load_favorites()

    if is_favorite(item["date"]):
        return

    favorites.append({
        "date": item["date"],
        "title": item["title"],
        "image_url": item["image_url"]
    })

    save_favorites(favorites)


def remove_favorite(item_date):
    favorites = [
        item for item in load_favorites()
        if item["date"] != item_date
    ]
    save_favorites(favorites)


# ---------------- API ----------------

@st.cache_data(ttl=3600, show_spinner=False)
def fetch_apod(date_string):
    return get_apod(date_string)


def load_image(target_date):
    with st.spinner(t("connecting_nasa")):
        return fetch_apod(target_date.isoformat())


# ---------------- SESSION ----------------
# 1. Önce ana tarih değişkenini başlat
if "current_date" not in st.session_state:
    st.session_state.current_date = date.today()

# 2. İlk NASA verisini yükle
if "current_data" not in st.session_state:
    try:
        st.session_state.current_data = load_image(
            st.session_state.current_date
        )
    except Exception as error:
        st.session_state.current_data = None
        st.session_state.initial_error = str(error)

# 3. Tarih seçicinin değişkenlerini başlat
if "date_year" not in st.session_state:
    st.session_state.date_year = (
        st.session_state.current_date.year
    )

if "date_month" not in st.session_state:
    st.session_state.date_month = (
        st.session_state.current_date.month
    )

if "date_day" not in st.session_state:
    st.session_state.date_day = (
        st.session_state.current_date.day
    )



# ---------------- SIDEBAR ----------------

with st.sidebar:

    current_lang = st.session_state.language

    st.markdown(f"""
    <div style="padding:10px 0 25px 0">
        <div style="font-size:30px">🌌</div>
        <div style="font-size:23px;font-weight:700;color:white;
                    font-family:'Space Grotesk'">
            SPACE DIARY
        </div>
        <div style="font-size:10px;color:#8293B2;
                    letter-spacing:2px">
            {t("brand_tagline")}
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(t("sidebar_explore"))

    st.markdown(t("sidebar_choose_date"))

    year = st.selectbox(
        t("year"),
        options=list(range(date.today().year, 1994, -1)),
        key="date_year"
    )

    month = st.selectbox(
        t("month"),
        options=list(range(1, 13)),
        format_func=lambda m: MONTHS[current_lang][m - 1],
        key="date_month"
    )
    today = date.today()

    max_day = calendar.monthrange(year, month)[1]
    if year == today.year and month == today.month:
        max_day = today.day

    # Ay değiştiğinde geçersiz günü düzelt
    if st.session_state.date_day > max_day:
        st.session_state.date_day = max_day

    day = st.selectbox(
        t("day"),
        options=list(range(1, max_day + 1)),
        key="date_day"
    )

    selected_date = date(year, month, day)

    
    if st.button(
        t("explore_this_day"),
        type="primary",
        use_container_width=True,
        key="explore_selected_date"
    ):
        try:
            data = load_image(selected_date)

            st.session_state.current_data = data
            st.session_state.current_date = selected_date

            st.rerun()

        except Exception as error:
            st.error(f"{t('nasa_api_error')}: {error}")

    st.divider()


    if st.button(t("random_discovery"), use_container_width=True):
        try:
            for _ in range(10):
                random_date = START_DATE + timedelta(
                    days=random.randint(
                        0, (date.today() - START_DATE).days
                    )
                )

                try:
                    data = load_image(random_date)
                    if data.get("image_url"):
                        st.session_state.current_data = data
                        st.session_state.current_date = random_date
                        st.rerun()
                except Exception:
                    continue

            st.error(t("no_image_found"))

        except Exception as error:
            st.error(str(error))

    st.divider()

    st.markdown(t("your_favorites"))

    favorites = load_favorites()

    if not favorites:
        st.caption(t("favorites_empty"))
    else:
        st.caption(t("saved_discoveries", count=len(favorites)))

        for item in reversed(favorites):
            with st.container():
                st.markdown(
                    f"**{item['title']}**"
                    f"<br><small style='color:#8293B2'>"
                    f"{item['date']}</small>",
                    unsafe_allow_html=True
                )

                col1, col2 = st.columns(2)

                if col1.button(t("open"), key=f"open_{item['date']}"):
                    try:
                        d = date.fromisoformat(item["date"])
                        st.session_state.current_data = load_image(d)
                        st.session_state.current_date = d
                        st.rerun()
                    except Exception as error:
                        st.error(str(error))

                if col2.button(t("remove"), key=f"remove_{item['date']}"):
                    remove_favorite(item["date"])
                    st.rerun()

    st.divider()

    st.caption(t("powered_by_nasa_apod"))
    st.caption(t("python_project"))


# ---------------- MAIN PAGE ----------------

st.markdown(f"""
<div class="hero">
    <div class="eyebrow">{t("hero_eyebrow")}</div>
    <div class="hero-title">
        {t("hero_title")}
    </div>
    <div class="hero-subtitle">
        {t("hero_subtitle")}
    </div>
</div>
""", unsafe_allow_html=True)

st.divider()

data = st.session_state.current_data

if data:

    # Navigation
    nav1, nav2, nav3 = st.columns([1, 3, 1])

    with nav1:
        if st.button(t("previous_day"), use_container_width=True):
            if st.session_state.current_date > START_DATE:
                new_date = st.session_state.current_date - timedelta(days=1)
                try:
                    st.session_state.current_data = load_image(new_date)
                    st.session_state.current_date = new_date
                    st.rerun()
                except Exception as error:
                    st.error(str(error))

    with nav2:
        st.markdown(
            f"<div style='text-align:center;color:#91A9FF;"
            f"font-weight:600;padding-top:10px'>"
            f"✦ {data['date']} ✦</div>",
            unsafe_allow_html=True
        )

    with nav3:
        if st.button(t("next_day"), use_container_width=True):
            if st.session_state.current_date < date.today():
                new_date = st.session_state.current_date + timedelta(days=1)
                try:
                    st.session_state.current_data = load_image(new_date)
                    st.session_state.current_date = new_date
                    st.rerun()
                except Exception as error:
                    st.error(str(error))

    st.write("")

    # Main image
    image_col, info_col = st.columns([1.8, 1], gap="large")

    with image_col:

        if data.get("media_type") == "image" and data.get("image_url"):

            st.image(
                data["image_url"],
                use_container_width=True
            )

        else:
            st.warning(t("not_an_image"))

            if data.get("page_url"):
                st.link_button(t("open_nasa_media"), data["page_url"])

    with info_col:

        st.markdown(
            f'<div class="section-label">{t("today_in_space")}</div>',
            unsafe_allow_html=True
        )

        st.markdown(
            f"<h2 style='font-size:29px;line-height:1.25'>"
            f"{data.get('title') or t('untitled')}</h2>",
            unsafe_allow_html=True
        )

        st.markdown(
            f"""
            <div class="info-card">
                <div class="info-caption">{t("observation_date")}</div>
                <div class="info-value">📅 {data.get('date', 'N/A')}</div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        st.markdown(
            f"""
            <div class="info-card">
                <div class="info-caption">{t("media_type")}</div>
                <div class="info-value">
                    ✦ {media_type_label(data.get('media_type'))}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

        st.write("")

        favorite_col, download_col = st.columns(2)

        with favorite_col:
            if is_favorite(data["date"]):
                st.button(
                    t("saved"),
                    disabled=True,
                    use_container_width=True
                )
            else:
                if st.button(
                    t("favorite"),
                    use_container_width=True
                ):
                    add_favorite(data)
                    st.rerun()

        with download_col:
            if data.get("image_url") and data.get("media_type") == "image":
                try:
                    image_response = requests.get(
                        data["image_url"],
                        timeout=20
                    )
                    image_response.raise_for_status()

                    st.download_button(
                        t("download"),
                        data=image_response.content,
                        file_name=f"space_{data['date']}.jpg",
                        mime="image/jpeg",
                        use_container_width=True
                    )
                except requests.RequestException:
                    st.caption(t("download_unavailable"))

        if data.get("page_url"):
            st.link_button(
                t("view_on_nasa"),
                data["page_url"],
                use_container_width=True
            )

    # Explanation
    st.write("")
    st.divider()

    st.markdown(t("story_behind"))

    st.markdown(
        f"""
        <div class="description-card">
            {data.get('explanation') or t('no_description')}
        </div>
        """,
        unsafe_allow_html=True
    )

else:
    st.error(
        getattr(
            st.session_state,
            "initial_error",
            t("nasa_load_error")
        )
    )

st.write("")
st.divider()

st.markdown(
    f"""
    <div style="text-align:center;padding:20px 0;color:#71839D">
        <div style="font-size:20px">✦</div>
        <div style="font-size:11px;letter-spacing:2px">
            {t("footer_keep_looking")}
        </div>
        <div style="font-size:10px;margin-top:8px">
            {t("footer_powered")}
        </div>
    </div>
    """,
    unsafe_allow_html=True
)
