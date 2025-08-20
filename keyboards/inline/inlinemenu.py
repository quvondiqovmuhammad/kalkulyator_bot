from aiogram.types import InlineKeyboardMarkup,InlineKeyboardButton

inlinekeymenu=InlineKeyboardMarkup(
    inline_keyboard=[

        [
            InlineKeyboardButton(text="🇺🇸USD 🔁 UZS🇺🇿",callback_data="usduzs"),
        ],
        [
            InlineKeyboardButton(text="🇪🇺EURO 🔁 UZS🇺🇿",callback_data="eurouzs"),
        ],
        [
            InlineKeyboardButton(text="🇷🇺RUB 🔁 UZS🇺🇿", callback_data="rubuzs"),
        ],
        [
            InlineKeyboardButton(text="🇹🇷TUR 🔁 UZS🇺🇿", callback_data="turuzs"),
        ],
        [
            InlineKeyboardButton(text="👨‍💻Admin", callback_data="admin"),
            # InlineKeyboardButton(text="🤑Valyutalar Kodi va Nomi", callback_data="moneylist"),
        ],

    ]
)

inline_kalkulyator_menu=InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text=" ",callback_data="no"),
            InlineKeyboardButton(text="C",callback_data="C"),
            InlineKeyboardButton(text="<=",callback_data="<="),
            InlineKeyboardButton(text="/",callback_data="/"),
        ],
        [
           InlineKeyboardButton(text="7",callback_data="7"),
           InlineKeyboardButton(text="8",callback_data="8"),
           InlineKeyboardButton(text="9",callback_data="9"),
           InlineKeyboardButton(text="*",callback_data="*"),
        ],
        [
            InlineKeyboardButton(text="4",callback_data="4"),
            InlineKeyboardButton(text="5",callback_data="5"),
            InlineKeyboardButton(text="6",callback_data="6"),
            InlineKeyboardButton(text="-",callback_data="-"),
        ],
        [
            InlineKeyboardButton(text="1",callback_data="1"),
            InlineKeyboardButton(text="2",callback_data="2"),
            InlineKeyboardButton(text="3",callback_data="3"),
            InlineKeyboardButton(text="+",callback_data="+"),
        ],
        [
            InlineKeyboardButton(text=" ",callback_data="no"),
            InlineKeyboardButton(text="0",callback_data="0"),
            InlineKeyboardButton(text=",",callback_data=","),
            InlineKeyboardButton(text="=",callback_data="="),
        ],
    ]
)


inline_obhavo_menu=InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="🏙 Shaharni tanlash",callback_data="shahar"),
            InlineKeyboardButton(text="📍 Lokatsiya orqali",callback_data="lokatsiya"),
        ],
    ]
)

inline_shahar_menu=InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Andijon",callback_data='andijon'),
            InlineKeyboardButton(text="Buxoro",callback_data='buxoro'),
            InlineKeyboardButton(text="Fargʻona",callback_data='fargona'),
        ],
        [
            InlineKeyboardButton(text="Jizzax",callback_data='jizzax'),
            InlineKeyboardButton(text="Xorazm",callback_data='xorazm'),
            InlineKeyboardButton(text="Namangan",callback_data='namangan'),
        ],
        [
            InlineKeyboardButton(text="Navoiy",callback_data='navoiy'),
            InlineKeyboardButton(text="Qashqadaryo",callback_data='qashqadaryo'),
            InlineKeyboardButton(text="Qoraqalpog\'iston",callback_data='qoraqalpogiston'),
        ],
        [
            InlineKeyboardButton(text="Samarqand",callback_data='samarqand'),
            InlineKeyboardButton(text="Sirdaryo",callback_data='siraryo'),
            InlineKeyboardButton(text="Surxondaryo",callback_data='surxondaryo'),
        ],
        [
            InlineKeyboardButton(text="Toshkent",callback_data='toshkent'),
        ],
    ],
)

inline_namozvaqtlari_menu=InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="🏙 Shaharni tanlash",callback_data="namoz_shahar"),
            # InlineKeyboardButton(text="📍 Lokatsiya orqali",callback_data="namoz_lokatsiya"),
        ],
    ]
)

inline_namoz_shahar_menu=InlineKeyboardMarkup(
    inline_keyboard=[
        [
            InlineKeyboardButton(text="Andijon",callback_data='namoz_city_andijon'),
            InlineKeyboardButton(text="Buxoro",callback_data='namoz_city_buxoro'),
            InlineKeyboardButton(text="Fargʻona",callback_data='namoz_city_fargona'),
        ],
        [
            InlineKeyboardButton(text="Jizzax",callback_data='namoz_city_jizzax'),
            InlineKeyboardButton(text="Xorazm",callback_data='namoz_city_xorazm'),
            InlineKeyboardButton(text="Namangan",callback_data='namoz_city_namangan'),
        ],
        [
            InlineKeyboardButton(text="Navoiy",callback_data='namoz_city_navoiy'),
            InlineKeyboardButton(text="Qashqadaryo",callback_data='namoz_city_qashqadaryo'),
            InlineKeyboardButton(text="Qoraqalpog\'iston",callback_data='namoz_city_qoraqalpogiston'),
        ],
        [
            InlineKeyboardButton(text="Samarqand",callback_data='namoz_city_samarqand'),
            InlineKeyboardButton(text="Sirdaryo",callback_data='namoz_city_siraryo'),
            InlineKeyboardButton(text="Surxondaryo",callback_data='namoz_city_surxondaryo'),
        ],
        [
            InlineKeyboardButton(text="Toshkent",callback_data='namoz_city_toshkent'),
        ],
    ],
)

