export const metadata = {
  title: "Контакты — Web-технологии",
};

export default function Contacts() {
  return (
    <main className="page">
      <section className="hero hero--compact">
        <p className="eyebrow">Страница /contacts</p>
        <h1>Контакты</h1>
        <p className="lead">
          Дополнительная страница учебного интернет-магазина.
        </p>
      </section>

      <section className="panel">
        <dl className="contacts">
          <div>
            <dt>Адрес</dt>
            <dd>г. Минск, ул. Московская, 17</dd>
          </div>
          <div>
            <dt>Телефон</dt>
            <dd>+375 (17) 200-00-00</dd>
          </div>
          <div>
            <dt>Электронная почта</dt>
            <dd>shop@example.by</dd>
          </div>
          <div>
            <dt>Режим работы</dt>
            <dd>Пн–Пт с 9:00 до 18:00</dd>
          </div>
        </dl>
      </section>
    </main>
  );
}
