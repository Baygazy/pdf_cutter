import fitz  # PyMuPDF
import time
import json


input_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\docGH301_RUS.pdf"
output_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\fixdocGH301_RUS.pdf"

doc = fitz.open(input_pdf)

mm = 2.835

for page_number, page in enumerate(doc):

    rect = page.rect
    width = rect.width
    height = rect.height

    ### area3 for GH101-102
    area3 = fitz.Rect(
        width - 21*mm,
        height - 21*mm,
        width - 19*mm,
        height - 8
    )

    ### area3 for GH101-102
    # area3 = fitz.Rect(
    #     width - 14*mm,
    #     height - 15*mm,
    #     width - 12*mm,
    #     height - 7
    # )
    ### area3 for GH001-002
    # area3 = fitz.Rect(
    #     width - 21*mm,
    #     height - 21*mm,
    #     width - 19*mm,
    #     height - 10
    # )

    ##🔴 рисуем область поиска
    # page.draw_rect(area3, color=(1, 0, 0), width=1)

    #====================del text also===================================================

    # Ищем линию в области
    to_move = []

    for d in page.get_drawings(extended=True):
        for item in d["items"]:
            if item[0] == "l":
                p1, p2 = item[1], item[2]

                if area3.contains(p1) and area3.contains(p2):
                    to_move.append((p1, p2, d["width"]))

    # Удаляем старые
    for p1, p2, width in to_move:
        w = width
        rect = fitz.Rect(
            min(p1.x, p2.x) - w,
            min(p1.y, p2.y) - w,
            max(p1.x, p2.x) + w,
            max(p1.y, p2.y) + w,
        )
        page.add_redact_annot(rect)

    page.apply_redactions()

    # Рисуем новые
    shift = 20
    for p1, p2, width in to_move:
        new_p1 = fitz.Point(p1.x + shift, p1.y)
        new_p2 = fitz.Point(p2.x + shift, p2.y)

        page.draw_line(new_p1, new_p2, width=width)
    #====================del text also===================================================

doc.save(
    output_pdf,
    garbage=4,
    deflate=True,
    clean=True
)

doc.close()
print("Готово!")