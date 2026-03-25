import fitz  # pip install pymupdf


# --- Настройки ---
input_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\GH001-003_RUS.pdf"
output_pdf = r"C:\Users\baygazy\Desktop\TFA-217-I  Система управления агрегатом Чертежи оборудования и электрические схемы Исполнительная документация\docGH001-003_RUS.pdf"


# открываем исходный документ
doc = fitz.open(input_pdf)

# создаём новый пустой PDF
new_doc = fitz.open()

##################################### список нужных страниц (нумерация с 0!)
# pages_to_extract = [16,17,21,22,23,24,25]   # например: 1-я, 3-я и 5-я страницы

# for p in pages_to_extract:
#     new_doc.insert_pdf(doc, from_page=p, to_page=p)

##################################### список нужных страниц (нумерация с 0!)
for p in range(38, 189):
    new_doc.insert_pdf(doc, from_page=p, to_page=p)

# сохраняем
new_doc.save(output_pdf)
new_doc.close()
doc.close()

print("Новый PDF сохранён:", output_pdf)