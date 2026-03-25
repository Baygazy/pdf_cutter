import fitz  # pip install pymupdf

input_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\GH001-003_RUS.pdf"
output_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\docGH001-003_RUS.pdf"

phrases_to_delete = [
    "GE Renewable Energy.",
    "Авторское право -",
    "КОНФИДЕНЦИАЛЬНО",
    "©",
    "Все права защищены.",
    "Воспроизведение любого характера любыми средствами,",
    "изменение,",
    "использование или раскрытие третьим сторонам",
    "без явного разрешения строго запрещено.",
    "КОНФИДЕНЦИАЛЬНО GE",
    "GERAL (KJT)",
    "GERAL (GSE)",
    "GE (MSI)",
    "Версия EPLAN",
    "2.9.4",
    "Простынь",
    "Покупатель",
    "Название проекта",
    "ПРОЕКТ РЕАБИЛИТАЦИИ ТОКТОГУЛЬСКОЙ ГЭС ФАЗА 2 И ФАЗА 3",
    "Номер заказа GE",
    "Датировано",
    "Учредил",
    "Проверено",
    "Одобренный",
    "Первый выпуск",
    "09-12-2019",
    "12/12/2019",
    "Name: H-908500CJA00-FS00TL-09_J_RUS.pdf",
    "Rev : J.4  Released : 8/21/2023 3:31:30 PM",
    "26-11-2019",
    "Version EPLAN",
    "H-908500CJA00-FS00TL-05_18_01_2024",
    "H-908500CJA00-FS00TL-09",
    "H-908500CJA00-FS00TL-01_M",
    "H-908500CJA00-FS00TL-13",
    "11-12-2019"
]

doc = fitz.open(input_pdf)
new_doc = fitz.open()

# страницы
for p in range(38, 189):
    page = doc[p]

    # ================= УДАЛЯЕМ ВСЕ ССЫЛКИ (фикс IndexError) =================
    links = page.get_links()
    for l in links:
        try:
            page.delete_link(l)
        except:
            pass

    # ================= УДАЛЯЕМ АННОТАЦИИ =================
    annot = page.first_annot
    while annot:
        next_annot = annot.next
        page.delete_annot(annot)
        annot = next_annot

    # ================= УДАЛЯЕМ ТЕКСТ =================
    for phrase in phrases_to_delete:
        areas = page.search_for(phrase)
        for rect in areas:
            page.add_redact_annot(rect)

    # ================= УДАЛЯЕМ ИЗОБРАЖЕНИЯ =================
    imgs = page.get_images(full=True)
    for img in imgs:
        rects = page.get_image_rects(img[0])
        for r in rects:
            page.add_redact_annot(r)

    # ================= ПРИМЕНЯЕМ REDACTION =================
    try:
        page.apply_redactions(
            images=fitz.PDF_REDACT_IMAGE_REMOVE,
            text=fitz.PDF_REDACT_TEXT_REMOVE
        )
    except Exception as e:
        print("Ошибка redaction на странице", p, ":", e)

    page.clean_contents()
    new_doc.insert_pdf(doc, from_page=p, to_page=p)

new_doc.save(output_pdf, garbage=4, deflate=True, clean=True)
new_doc.close()
doc.close()

print("Новый PDF сохранён:", output_pdf)
