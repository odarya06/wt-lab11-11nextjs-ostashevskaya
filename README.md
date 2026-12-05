# WT-11. Обзорная работа с Next.js

Учебное приложение интернет-магазина на Next.js 16 (App Router, TypeScript).
Лабораторная работа WT-11 по дисциплине «Web-технологии».

## Возможности

- главная страница `/`;
- страница «О приложении» `/about`;
- каталог товаров `/products`;
- динамическая страница товара `/products/[id]`;
- страница контактов `/contacts` (дополнительное задание);
- API-маршрут `GET /api/products`, возвращающий JSON;
- компонент `ProductCard` с категорией, описанием, ценой и признаком наличия;
- навигация между страницами через `next/link`;
- серверный компонент страницы товаров, получающий данные из API.

## Требования

- Node.js 18.18 или новее (проверено на Node.js 22.23.5);
- npm 10.

## Запуск

```bash
npm install
npm run dev
```

Приложение откроется по адресу <http://localhost:3000>.

Маршруты:

| Метод | URL | Назначение |
| --- | --- | --- |
| GET | `/` | главная страница |
| GET | `/about` | о приложении |
| GET | `/products` | каталог товаров |
| GET | `/products/1` | карточка товара (дополнительное задание) |
| GET | `/contacts` | контакты (дополнительное задание) |
| GET | `/api/products` | JSON со списком товаров |

## Структура

```text
wt-lab11-11nextjs-ostashevskaya/
├── app/
│   ├── about/page.tsx
│   ├── api/products/route.ts
│   ├── components/ProductCard.tsx
│   ├── contacts/page.tsx
│   ├── products/[id]/page.tsx
│   ├── products/page.tsx
│   ├── globals.css
│   ├── layout.tsx
│   └── page.tsx
├── lib/products.ts
├── public/
├── package.json
├── next.config.ts
└── tsconfig.json
```

## Сборка

```bash
npm run build
npm start
```

## Материалы проверки

- `docs/screenshots/` — скриншоты страниц, кода и терминала;
- `docs/terminal/` — сохранённый вывод команд;
- `docs/otchet/wt-lab11-ostashevskaya.docx` — отчёт;
- `docs/otchet/wt-lab11-ostashevskaya.pdf` — PDF-версия отчёта;
- `docs/tools/` — генераторы скриншотов и отчёта.
