#!/usr/bin/env python3
"""Сборка отчёта по лабораторной работе WT-11 в формате DOCX."""

from pathlib import Path

from docx import Document
from docx.enum.table import WD_ALIGN_VERTICAL, WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_TAB_ALIGNMENT
from docx.enum.style import WD_STYLE_TYPE
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt
from PIL import Image

BASE_DIR = Path(__file__).resolve().parents[2]
SCREENSHOTS = BASE_DIR / "docs" / "screenshots"
REPORT_DIR = BASE_DIR / "docs" / "otchet"
REPORT_DIR.mkdir(parents=True, exist_ok=True)

BODY_WIDTH = Cm(16.5)
GITHUB_URL = "https://github.com/odarya06/wt-lab11-11nextjs-ostashevskaya"

doc = Document()

# ---------------------------------------------------------------------------
# Параметры страницы и стили
# ---------------------------------------------------------------------------
section = doc.sections[0]
section.page_width = Cm(21)
section.page_height = Cm(29.7)
section.left_margin = Cm(3)
section.right_margin = Cm(1.5)
section.top_margin = Cm(2)
section.bottom_margin = Cm(2)

normal = doc.styles["Normal"]
normal.font.name = "Times New Roman"
normal.font.size = Pt(14)
normal.element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
normal.paragraph_format.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
normal.paragraph_format.line_spacing = 1.5
normal.paragraph_format.first_line_indent = Cm(1.25)
normal.paragraph_format.space_before = Pt(0)
normal.paragraph_format.space_after = Pt(0)


def add_style(name, font="Times New Roman", size=14, bold=False, italic=False,
              align=WD_ALIGN_PARAGRAPH.JUSTIFY, line=1.5, first=Cm(1.25),
              before=0, after=0):
    style = doc.styles.add_style(name, WD_STYLE_TYPE.PARAGRAPH)
    style.base_style = doc.styles["Normal"]
    style.font.name = font
    style.font.size = Pt(size)
    style.font.bold = bold
    style.font.italic = italic
    style.element.rPr.rFonts.set(qn("w:eastAsia"), font)
    pf = style.paragraph_format
    pf.alignment = align
    pf.line_spacing = line
    pf.first_line_indent = first
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    return style


heading = add_style("SectionHeading", size=15, bold=True,
                    align=WD_ALIGN_PARAGRAPH.CENTER, first=Cm(0),
                    before=12, after=12)
heading.paragraph_format.keep_with_next = True
heading.paragraph_format.outline_level = 1

caption = add_style("CaptionText", size=12, bold=True,
                    align=WD_ALIGN_PARAGRAPH.CENTER, line=1.0,
                    first=Cm(0), after=12)
caption.paragraph_format.keep_together = True

table_text = add_style("TableText", size=11, line=1.0,
                       align=WD_ALIGN_PARAGRAPH.LEFT, first=Cm(0),
                       before=0, after=0)
table_text.paragraph_format.keep_together = True


# ---------------------------------------------------------------------------
# Вспомогательные функции
# ---------------------------------------------------------------------------
def para(text="", lead=None, style=None, align=None, first=None, bold=None,
         size=None, space_before=None, space_after=None):
    p = doc.add_paragraph(style=style or "Normal")
    if lead:
        r = p.add_run(lead)
        r.bold = True
    if text:
        p.add_run(text)
    if align is not None:
        p.alignment = align
    if first is not None:
        p.paragraph_format.first_line_indent = first
    if bold is not None:
        for run in p.runs:
            run.bold = bold
    if size is not None:
        for run in p.runs:
            run.font.size = Pt(size)
    if space_before is not None:
        p.paragraph_format.space_before = Pt(space_before)
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    return p


def h(text):
    return doc.add_paragraph(text, style="SectionHeading")


def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_cell_margins(cell, top=60, start=100, bottom=60, end=100):
    tc_pr = cell._tc.get_or_add_tcPr()
    tc_mar = tc_pr.first_child_found_in("w:tcMar")
    if tc_mar is None:
        tc_mar = OxmlElement("w:tcMar")
        tc_pr.append(tc_mar)
    for tag, value in (("top", top), ("start", start), ("bottom", bottom),
                       ("end", end)):
        node = tc_mar.find(qn("w:" + tag))
        if node is None:
            node = OxmlElement("w:" + tag)
            tc_mar.append(node)
        node.set(qn("w:w"), str(value))
        node.set(qn("w:type"), "dxa")


def no_split(row):
    tr_pr = row._tr.get_or_add_trPr()
    cant = OxmlElement("w:cantSplit")
    cant.set(qn("w:val"), "true")
    tr_pr.append(cant)


def add_figure(filename, caption_text, width_cm=16.0, max_height_cm=19.0):
    path = SCREENSHOTS / filename
    if not path.exists():
        print("Нет файла:", path)
        return False

    with Image.open(path) as image:
        pixel_width, pixel_height = image.size

    width = Cm(width_cm)
    height = width * pixel_height / pixel_width
    max_height = Cm(max_height_cm)
    if height > max_height:
        width = width * max_height / height

    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(0)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(path), width=width)

    cap = doc.add_paragraph(caption_text, style="CaptionText")
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    return True


def add_table(caption_text, headers, rows, widths=None):
    cap = doc.add_paragraph(caption_text, style="CaptionText")
    cap.alignment = WD_ALIGN_PARAGRAPH.LEFT
    cap.paragraph_format.keep_with_next = True

    table = doc.add_table(rows=1, cols=len(headers))
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    if widths is None:
        widths = [BODY_WIDTH.cm / len(headers)] * len(headers)

    header = table.rows[0]
    no_split(header)
    tr_pr = header._tr.get_or_add_trPr()
    tbl_header = OxmlElement("w:tblHeader")
    tbl_header.set(qn("w:val"), "true")
    tr_pr.append(tbl_header)

    for i, text in enumerate(headers):
        cell = header.cells[i]
        cell.width = Cm(widths[i])
        shade(cell, "D9E2F3")
        set_cell_margins(cell)
        cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
        p = cell.paragraphs[0]
        p.style = "TableText"
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.keep_with_next = True
        r = p.add_run(text)
        r.bold = True

    for row_index, row in enumerate(rows):
        table_row = table.add_row()
        no_split(table_row)
        for i, value in enumerate(row):
            cell = table_row.cells[i]
            cell.width = Cm(widths[i])
            set_cell_margins(cell)
            cell.vertical_alignment = WD_ALIGN_VERTICAL.CENTER
            p = cell.paragraphs[0]
            p.style = "TableText"
            if row_index < len(rows) - 1:
                p.paragraph_format.keep_with_next = True
            p.add_run(str(value))

    doc.add_paragraph().paragraph_format.space_after = Pt(0)


def title_line(text, bold=False, size=14):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run(text)
    r.bold = bold
    r.font.size = Pt(size)
    return p


def empty_lines(count):
    for _ in range(count):
        p = doc.add_paragraph()
        p.paragraph_format.first_line_indent = Cm(0)


def bullets(items):
    for item in items:
        para(item, style="Normal", first=Cm(1.25))


# ---------------------------------------------------------------------------
# Титульный лист
# ---------------------------------------------------------------------------
title_line("АКАДЕМИЯ УПРАВЛЕНИЯ ПРИ ПРЕЗИДЕНТЕ РЕСПУБЛИКИ БЕЛАРУСЬ", size=12.5)
title_line("Институт управленческих кадров")
title_line("Кафедра управления информационными ресурсами")
title_line("Учебная дисциплина «Web-технологии»")
empty_lines(7)
title_line("ОТЧЁТ", bold=True)
title_line("по лабораторной работе № 11", bold=True)
title_line("«Разработка веб-приложений", bold=True)
title_line("с использованием Next.js»", bold=True)
empty_lines(6)

for label, value in (("Студент УИР-1", "Д. А. Осташевская"),
                     ("Преподаватель", "И. А. Юрча")):
    p = doc.add_paragraph()
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.tab_stops.add_tab_stop(BODY_WIDTH, WD_TAB_ALIGNMENT.RIGHT)
    p.add_run(label + "\t" + value)

empty_lines(5)
title_line("Минск 2026")

doc.add_page_break()

# ---------------------------------------------------------------------------
# Введение
# ---------------------------------------------------------------------------
para(
    lead="Цель работы: ",
    text="познакомиться с фреймворком Next.js и его основными возможностями "
         "для разработки современных веб-приложений. В ходе работы необходимо "
         "создать небольшое приложение, изучить структуру проекта Next.js, "
         "реализовать несколько страниц, настроить маршрутизацию, создать "
         "компоненты интерфейса, получить данные на стороне сервера, "
         "реализовать простой API-маршрут, проверить приложение и опубликовать "
         "проект в GitHub."
)

para(lead="Предметная область: ",
     text="«Интернет-магазин». Основная сущность — товар (Product). Набор "
          "товаров согласован с предметной областью лабораторной работы WT-10 "
          "и включает наименование, цену, категорию, описание и признак "
          "наличия.")

para(lead="Исходные данные: ",
     text="новый проект Next.js, созданный с помощью create-next-app. "
          "Приложение не использует базу данных: список товаров хранится "
          "в модуле lib/products.ts и отдаётся API-маршрутом /api/products. "
          "Такой вариант соответствует обзорному характеру работы и позволяет "
          "сосредоточиться на маршрутизации, серверных компонентах и API Routes.")

add_table(
    "Таблица 1 – Используемые версии программного обеспечения",
    ["Компонент", "Версия"],
    [
        ["Node.js", "22.23.5"],
        ["npm", "10.9.9"],
        ["Next.js", "16.5.0"],
        ["React / React DOM", "19.3.1"],
        ["TypeScript", "5.9.3"],
        ["ESLint", "10.16.0"],
        ["Браузер для проверки", "Google Chrome"],
    ],
    widths=[8.0, 8.5],
)

para("Проект создан с параметрами: TypeScript — Yes, ESLint — Yes, "
     "Tailwind CSS — No, каталог src — No, App Router — Yes, настройка "
     "import alias — No. Используется современный механизм маршрутизации "
     "App Router.")

# ---------------------------------------------------------------------------
# 1. Создание проекта
# ---------------------------------------------------------------------------
h("1. Создание проекта Next.js")

para("Перед созданием проекта проверены версии Node.js и npm (рисунок 1). "
     "Проект создан командой npx create-next-app@latest с указанием "
     "необходимых параметров (рисунок 2).")
add_figure("term-01-versions.png",
           "Рисунок 1 – Версии Node.js и npm", width_cm=16.0)
add_figure("term-02-create.png",
           "Рисунок 2 – Создание проекта Next.js", width_cm=15.0)

para("После создания проекта изучена его структура (рисунок 3). Каталог app "
     "содержит страницы и серверную логику, каталог public — статические "
     "файлы. Файл page.tsx определяет страницу маршрута, layout.tsx — общий "
     "макет, globals.css — глобальные стили.")
add_figure("term-03-structure.png",
           "Рисунок 3 – Структура проекта WT-11", width_cm=14.0)

para("Файл package.json содержит зависимости и команды проекта (рисунок 4). "
     "Для запуска используется npm run dev, для производственной сборки — "
     "npm run build, для проверки кода — npm run lint.")
add_figure("code-01-package.png", "Рисунок 4 – Файл package.json",
           width_cm=13.5)

para("В файле next.config.ts отключён индикатор разработки, чтобы он не "
     "попадал на скриншоты страниц. Остальные настройки оставлены по "
     "умолчанию (рисунок 5).")
add_figure("code-12-config.png", "Рисунок 5 – Файл next.config.ts",
           width_cm=13.5)

# ---------------------------------------------------------------------------
# 2. Маршрутизация, макет и главная страница
# ---------------------------------------------------------------------------
h("2. Маршрутизация, общий макет и главная страница")

para("В App Router структура каталогов связана с URL-структурой приложения. "
     "Файл app/page.tsx соответствует адресу /, файл app/about/page.tsx — "
     "адресу /about, файл app/products/page.tsx — адресу /products. Общий "
     "макет приложения задан в app/layout.tsx: он содержит шапку с названием "
     "магазина, навигацию и подвал. Для переходов используется компонент Link "
     "из next/link (рисунок 6).")
add_figure("code-02-layout.png",
           "Рисунок 6 – Общий макет и навигация", width_cm=13.5)

para("Главная страница содержит заголовок, краткое описание работы, кнопки "
     "перехода к товарам и странице «О приложении», а также три блока с "
     "основными возможностями Next.js (рисунок 7). Внешний вид главной "
     "страницы показан на рисунке 8.")
add_figure("code-03-home.png",
           "Рисунок 7 – Код главной страницы", width_cm=13.5)
add_figure("ui-01-home.png",
           "Рисунок 8 – Главная страница приложения", width_cm=15.5)

para("Страница «О приложении» создана в файле app/about/page.tsx (рисунок 9). "
     "Она содержит описание дисциплины и перечень использованных технологий. "
     "Результат открытия страницы /about показан на рисунке 10.")
add_figure("code-04-about.png",
           "Рисунок 9 – Код страницы /about", width_cm=13.5)
add_figure("ui-02-about.png",
           "Рисунок 10 – Страница /about", width_cm=15.5)

# ---------------------------------------------------------------------------
# 3. Товары и компонент
# ---------------------------------------------------------------------------
h("3. Страница товаров и компонент ProductCard")

para("Данные товаров вынесены в модуль lib/products.ts (рисунок 11). Каждый "
     "товар содержит идентификатор, наименование, цену, категорию, описание "
     "и признак наличия. Модуль используется и страницей, и API-маршрутом.")
add_figure("code-10-data.png",
           "Рисунок 11 – Данные товаров в lib/products.ts", width_cm=13.5)

para("Страница /products реализована как серверный компонент. Функция "
     "getProducts выполняет серверный fetch к API-маршруту /api/products "
     "с параметром cache: \"no-store\" и возвращает массив товаров. Страница "
     "формирует сетку карточек (рисунок 12).")
add_figure("code-05-products.png",
           "Рисунок 12 – Код страницы /products", width_cm=13.5)

para("Для отображения товара создан компонент ProductCard (рисунок 13). "
     "Он принимает параметры через props: идентификатор, наименование, цену, "
     "категорию, описание и признак наличия. В компоненте используются "
     "категория, описание, кнопка «Подробнее» и badge наличия — это "
     "дополнительное задание варианта 1.")
add_figure("code-06-card.png",
           "Рисунок 13 – Компонент ProductCard", width_cm=13.5)

para("Внешний вид страницы /products с шестью товарами показан на рисунке 14. "
     "Данные на страницу поступают из API-маршрута, а не хранятся в самой "
     "странице: цепочка выглядит как /products → серверный компонент → "
     "GET /api/products → JSON → HTML.")
add_figure("ui-03-products.png",
           "Рисунок 14 – Страница /products", width_cm=15.5)

# ---------------------------------------------------------------------------
# 4. API-маршрут
# ---------------------------------------------------------------------------
h("4. API-маршрут /api/products")

para("API-маршрут создан в файле app/api/products/route.ts (рисунок 15). "
     "Функция GET возвращает список товаров с помощью Response.json. Next.js "
     "поддерживает обработчики HTTP-запросов внутри проекта, поэтому API "
     "и интерфейс находятся в одном приложении.")
add_figure("code-07-api.png",
           "Рисунок 15 – API-маршрут /api/products", width_cm=13.5)

para("Проверка запроса через curl показана на рисунке 16: сервер возвращает "
     "JSON-массив с товарами и код 200. Тот же результат в браузере показан "
     "на рисунке 17.")
add_figure("term-07-api.png",
           "Рисунок 16 – Ответ GET /api/products", width_cm=16.0)
add_figure("ui-06-api.png",
           "Рисунок 17 – JSON в браузере", width_cm=15.5)

# ---------------------------------------------------------------------------
# 5. Дополнительные задания
# ---------------------------------------------------------------------------
h("5. Дополнительные задания")

para("Выполнены все три дополнительных задания. В компоненте ProductCard "
     "добавлены категория, описание, кнопка и признак доступности товара "
     "(вариант 1). Создана страница контактов /contacts (вариант 2). "
     "Реализован динамический маршрут /products/[id] (вариант 3).")

para("Динамическая страница товара использует параметр маршрута id. "
     "В Next.js параметры динамического сегмента приходят как Promise, "
     "поэтому в серверном компоненте выполняется await params. Если товар "
     "с указанным идентификатором не найден, вызывается notFound(). Код "
     "страницы показан на рисунке 18, результат открытия /products/1 — "
     "на рисунке 19.")
add_figure("code-08-detail.png",
           "Рисунок 18 – Динамический маршрут /products/[id]", width_cm=13.5)
add_figure("ui-04-product-detail.png",
           "Рисунок 19 – Страница товара /products/1", width_cm=15.5)

para("Страница контактов создана в файле app/contacts/page.tsx (рисунок 20). "
     "Она содержит адрес, телефон, электронную почту и режим работы "
     "(рисунок 21).")
add_figure("code-09-contacts.png",
           "Рисунок 20 – Код страницы /contacts", width_cm=13.5)
add_figure("ui-05-contacts.png",
           "Рисунок 21 – Страница /contacts", width_cm=15.5)

add_table(
    "Таблица 2 – Выполненные дополнительные задания",
    ["Вариант", "Задание", "Реализация"],
    [
        ["1", "Расширенная карточка товара",
         "категория, описание, кнопка, признак наличия"],
        ["2", "Страница контактов",
         "app/contacts/page.tsx, маршрут /contacts"],
        ["3", "Параметр маршрута",
         "app/products/[id]/page.tsx, маршрут /products/1"],
    ],
    widths=[2.6, 5.4, 8.5],
)

# ---------------------------------------------------------------------------
# 6. Проверка приложения
# ---------------------------------------------------------------------------
h("6. Проверка приложения")

para("Приложение запущено командой npm run dev (рисунок 22). В терминале "
     "видно, что сервер Next.js 16.5.0 готов к работе, а все запрошенные "
     "маршруты возвращают код 200.")
add_figure("term-04-dev.png",
           "Рисунок 22 – Запуск приложения npm run dev", width_cm=16.0)

para("Производственная сборка выполнена командой npm run build (рисунок 23). "
     "Сборка завершилась успешно: статические страницы /, /about и /contacts "
     "сформированы заранее, страницы /products и /products/[id], а также "
     "API-маршрут /api/products отмечены как динамические.")
add_figure("term-05-build.png",
           "Рисунок 23 – Производственная сборка", width_cm=15.0)

para("Проверка ESLint выполнена командой npm run lint (рисунок 24). Ошибок "
     "и предупреждений нет.")
add_figure("term-06-lint.png",
           "Рисунок 24 – Проверка ESLint", width_cm=16.0)

para("Результаты проверки маршрутов сведены в таблицу 3.")
add_table(
    "Таблица 3 – Результаты проверки приложения",
    ["URL", "Назначение", "Результат"],
    [
        ["/", "главная страница", "200, страница отображается"],
        ["/about", "страница «О приложении»", "200, страница отображается"],
        ["/products", "каталог товаров", "200, шесть карточек товаров"],
        ["/products/1", "карточка товара", "200, данные товара Id=1"],
        ["/contacts", "контакты", "200, контактные данные"],
        ["/api/products", "JSON со списком товаров", "200, JSON-массив"],
    ],
    widths=[4.0, 6.5, 6.0],
)

# ---------------------------------------------------------------------------
# 7. GitHub
# ---------------------------------------------------------------------------
h("7. Публикация проекта в GitHub")

para("Проект инициализирован как Git-репозиторий, добавлен первый коммит и "
     "создан удалённый репозиторий на GitHub. Команды публикации:")
para("git init", style="Normal", first=Cm(1.25), bold=True)
para("git add .", style="Normal", first=Cm(1.25), bold=True)
para('git commit -m "Создано приложение Next.js"', style="Normal",
     first=Cm(1.25), bold=True)
para("git branch -M main", style="Normal", first=Cm(1.25), bold=True)
para("git remote add origin " + GITHUB_URL + ".git", style="Normal",
     first=Cm(1.25), bold=True)
para("git push -u origin main", style="Normal", first=Cm(1.25), bold=True)

para("Удалённый репозиторий и история коммитов показаны на рисунке 25.")
add_figure("term-08-git.png", "Рисунок 25 – Git-репозиторий",
           width_cm=16.0)

para("Ссылка на репозиторий: " + GITHUB_URL)

# ---------------------------------------------------------------------------
# 8. Вывод
# ---------------------------------------------------------------------------
h("Вывод")

para("В ходе лабораторной работы создано веб-приложение на Next.js с "
     "использованием App Router и TypeScript. Реализованы главная страница, "
     "страница «О приложении», каталог товаров, динамическая страница товара "
     "и страница контактов. Настроена маршрутизация на основе структуры "
     "каталогов, создан общий макет с навигацией через компонент Link.")

para("Страница товаров получает данные на сервере из API-маршрута "
     "/api/products, который возвращает JSON. Компонент ProductCard "
     "параметризован и отделяет представление товара от данных. Выполнены "
     "все три дополнительных задания. Приложение успешно запускается "
     "командой npm run dev, проходит производственную сборку npm run build "
     "и проверку ESLint, а проект опубликован в GitHub.")

# ---------------------------------------------------------------------------
# Сохранение
# ---------------------------------------------------------------------------
output = REPORT_DIR / "wt-lab11-ostashevskaya.docx"
doc.save(output)
print("Отчёт сохранён:", output)
