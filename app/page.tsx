import Link from "next/link";

export default function Home() {
  return (
    <main className="page">
      <section className="hero">
        <p className="eyebrow">Лабораторная работа WT-11</p>
        <h1>Web-технологии</h1>
        <p className="lead">
          Обзорная работа по Next.js. Разработка современных веб-приложений
          с использованием React и Next.js.
        </p>

        <nav className="hero__nav" aria-label="Основная навигация">
          <Link className="button" href="/products">
            Перейти к товарам
          </Link>
          <Link className="button button--secondary" href="/about">
            О приложении
          </Link>
        </nav>
      </section>

      <section className="features">
        <article className="feature">
          <h2>App Router</h2>
          <p>
            Маршруты создаются структурой каталогов: каждый файл page.tsx
            соответствует отдельному URL.
          </p>
        </article>
        <article className="feature">
          <h2>Серверные компоненты</h2>
          <p>
            Страница товаров получает данные на сервере и формирует готовый
            HTML до отправки в браузер.
          </p>
        </article>
        <article className="feature">
          <h2>API Routes</h2>
          <p>
            Обработчик app/api/products/route.ts возвращает список товаров
            в формате JSON.
          </p>
        </article>
      </section>
    </main>
  );
}
