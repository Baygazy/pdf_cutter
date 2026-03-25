import fitz  # PyMuPDF

input_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\docGH001-003_RUS.pdf"
output_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\fixdocGH001-003_RUS.pdf"

doc = fitz.open(input_pdf)


mm = 2.835

for page in doc:

    rect = page.rect
    width = rect.width
    height = rect.height

    # Область 1 (правый угол)
    area1 = fitz.Rect(
        width - 19.6*mm,
        height - 20*mm,
        width,
        height
    )

    # Область 2 (левый угол)
    area2 = fitz.Rect(
        width - 28*mm,
        height - 20*mm,
        width - 20.2*mm,
        height
    )

    # 🔴 Рисуем рамки
    page.draw_rect(area1, color=(1,0,0), width=1)
    page.draw_rect(area2, color=(1,0,0), width=1)

    words = page.get_text("words")

    for w in words:

        r = fitz.Rect(w[:4])

        if area1.intersects(r) or area2.intersects(r):
            page.add_redact_annot(r)

    page.apply_redactions(images=0, graphics=0)

doc.save(
    output_pdf,
    garbage=4,
    deflate=True,
    clean=True
)

doc.close()
print("Готово!")