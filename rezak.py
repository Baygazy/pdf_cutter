import fitz  # pip install pymupdf

input_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\GH001-003_RUS.pdf"
output_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\docGH001-003_RUS.pdf"

doc = fitz.open(input_pdf)
new_doc = fitz.open()

for p in range(38, 189):
    page = doc[p]

    # найти все изображения
    imgs = page.get_images(full=True)

    if imgs:
        # помечаем области изображений (без заливки!)
        for img in imgs:
            rects = page.get_image_rects(img[0])
            for r in rects:
                page.add_redact_annot(r)  # без fill → ничего не закрашивает

        # применяем УДАЛЕНИЕ изображений
        page.apply_redactions(images=fitz.PDF_REDACT_IMAGE_REMOVE)

        # очистка content-stream (убирает мусор и ссылки на картинки)
        page.clean_contents()

    # вставляем очищенную страницу
    new_doc.insert_pdf(doc, from_page=p, to_page=p)

# сохраняем с полной очисткой мусора
new_doc.save(output_pdf, garbage=4, deflate=True, clean=True)
new_doc.close()
doc.close()

print("Готово. Изображения полностью удалены:", output_pdf)
