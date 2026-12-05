export const metadata = {
  title: "О приложении — Web-технологии",
};

export default function About() {
  return (
    <main className="page">
      <section className="hero hero--compact">
        <p className="eyebrow">Страница /about</p>
        <h1>О приложении</h1>
        <p className="lead">
          Это учебное приложение по дисциплине «Web-технологии».
          Приложение разработано с использованием Next.js и React.
        </p>
      </section>

      <section className="panel">
        <h2>Используемые технологии</h2>
        <ul className="list">
          <li>Next.js 16 с App Router;</li>
          <li>React 19 и серверные компоненты;</li>
          <li>TypeScript;</li>
          <li>API Route для получения списка товаров;</li>
          <li>Git и GitHub для хранения проекта.</li>
        </ul>
      </section>
    </main>
  );
}
