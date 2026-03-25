import fitz  # pip install pymupdf

input_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\GH001-003_RUS.pdf"
output_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\docGH001-003_RUS.pdf"

doc = fitz.open(input_pdf)
new_doc = fitz.open()

for p in range(38, 189):
    page = doc[p]

    # --- находим все изображения на странице ---
    images = page.get_images(full=True)

    for img in images:
        xref = img[0]

        # получаем ВСЕ места, где это изображение нарисовано
        rects = page.get_image_rects(xref)

        for r in rects:
            page.add_redact_annot(r, fill=(1, 1, 1))  # белая заливка

    # --- применяем удаление именно изображений ---
    if images:
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_REMOVE)

    # копируем очищенную страницу
    new_doc.insert_pdf(doc, from_page=p, to_page=p)

new_doc.save(output_pdf, garbage=4, deflate=True)
new_doc.close()
doc.close()

print("Готово. Все растровые изображения удалены:", output_pdf)
