
input_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\docGH001-003_RUS.pdf"
output_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\fixdocGH001-003_RUS.pdf"

import fitz



FONT_PATH = r"C:\Windows\Fonts\arial.ttf"   # <<< УКАЖИ ШРИФТ

MM_TO_PT = 2.83465

# координаты из твоего чертежа (мм)
X_MM = 405
Y_MM = 5     # нижняя строка (текущий лист)

LINE_MM = 5    # расстояние между строками (мм)

FONT_SIZE = 10


# ---------------- ОБРАБОТКА ----------------

doc = fitz.open(input_pdf)
total_pages = len(doc)

for i, page in enumerate(doc):

    page_h = page.rect.height

    # ---- перевод мм → PDF ----
    x = X_MM * MM_TO_PT
    y_current = page_h - (Y_MM * MM_TO_PT)
    y_next = page_h - ((Y_MM + LINE_MM) * MM_TO_PT)
    y_total = page_h - ((Y_MM + 2 * LINE_MM) * MM_TO_PT)

    # ---- номера ----
    current_num = i + 1
    next_num = i + 2 if i + 2 <= total_pages else total_pages

    # ---- вставка ----
    page.insert_text((x, y_total), f"{total_pages}", fontsize=FONT_SIZE)
    page.insert_text((x, y_next), f"{next_num}", fontsize=FONT_SIZE)
    page.insert_text((x, y_current), f"{current_num}", fontsize=FONT_SIZE)

    # ---- слово "Лист" ----
    page.insert_text(
        (x - 40, y_current),
        "Лист",
        fontsize=FONT_SIZE,
        fontfile=FONT_PATH
    )


# ---- сохранение без увеличения размера ----
doc.save(
    output_pdf,
    garbage=4,
    deflate=True,
    clean=True
)

doc.close()

print("ГОТОВО:", output_pdf)
