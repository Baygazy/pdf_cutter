

input_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\fixtextdocGH301_RUS.pdf"
output_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\RevfixtextdocGH301_RUS.pdf"


import fitz  # PyMuPDF


doc = fitz.open(input_pdf)

for page in doc:

    # Размер страницы
    rect = page.rect

    width = rect.width
    height = rect.height

    # Правая нижняя область (примерно 30мм x 20мм)
    # 1 мм ≈ 2.835 pt

    mm = 2.835

    area = fitz.Rect(
        width - width,              # слева
        height - 25 * mm,           # сверху
        width - width  + 50 * mm,   # справа
        height                      # снизу
    )
    # # 🔴 Рисуем красную рамку
    # page.draw_rect(
    #     area,
    #     color=(1, 0, 0),   # RGB красный
    #     width=1
    # )
    # Поиск текста внутри области
    words = page.get_text("words")

    for w in words:

        word_rect = fitz.Rect(w[:4])

        if area.intersects(word_rect):

            # Добавляем удаление текста
            page.add_redact_annot(word_rect)

    # Применяем удаление
    page.apply_redactions(
        images=0,
        graphics=0
    )

doc.save(
    output_pdf,
    garbage=4,
    deflate=True,
    clean=True
)
doc.close()
print("Готово!")

