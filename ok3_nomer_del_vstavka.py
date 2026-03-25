import fitz  # PyMuPDF


input_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\fixdocGH301_RUS.pdf"
output_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\fixtextdocGH301_RUS.pdf"

doc = fitz.open(input_pdf)

mm = 2.835

#Font register
font_path = r"C:\Windows\Fonts\arial.ttf"

font = fitz.Font(fontfile=font_path)

total_pages = len(doc)

for page_number, page in enumerate(doc):

    rect = page.rect
    width = rect.width
    height = rect.height

    # Область 1 (правый угол)
    area1 = fitz.Rect(
        width - 19.6*mm,
        height - 21*mm,
        width,
        height - 7
    )

    # Область 2 (левый угол)
    area2 = fitz.Rect(
        width - 28*mm,
        height - 21*mm,
        width - 20.2*mm,
        height - 7
    )
    
    # Красные рамки (для проверки)
    # page.draw_rect(area1, color=(1,0,0), width=1)
    # page.draw_rect(area2, color=(1,0,0), width=1)

    # Удаление текста
    words = page.get_text("words")

    for w in words:

        r = fitz.Rect(w[:4])

        if area1.intersects(r) or area2.intersects(r):
            page.add_redact_annot(r)

    page.apply_redactions(images=0, graphics=0)

    # ====================
    # TextWriter Вставка текста
    # ====================

    tw = fitz.TextWriter(page.rect)

    # Левая область
    y = area2.y0 + 12

    tw.append(
        (area2.x0+2, y+5),
        "Листов",
        font=font,
        fontsize=7
    )

    tw.append(
        (area2.x0+2, y+21),
        "Лист",
        font=font,
        fontsize=7
    )

    tw.append(
        (area2.x0+2, y+33),
        "Следующий",
        font=font,
        fontsize=7
    )

    # Правая область

    current_page = page_number+1
    next_page = current_page+1

    if next_page > total_pages:
        next_page = "-"

    x = area1.x1 - 20
    y = area1.y0 + 12

    tw.append((x-2,y+5), str(total_pages), font=font, fontsize=7)
    tw.append((x-2,y+21), str(current_page), font=font, fontsize=7)
    tw.append((x-2,y+33), str(next_page), font=font, fontsize=7)

    tw.write_text(page)

doc.save(
    output_pdf,
    garbage=4,
    deflate=True,
    clean=True
)

doc.close()
print("Готово!")