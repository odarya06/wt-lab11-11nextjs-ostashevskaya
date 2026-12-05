import type { Metadata } from "next";
import Link from "next/link";
import "./globals.css";

export const metadata: Metadata = {
  title: "Интернет-магазин — Web-технологии",
  description: "Учебное приложение на Next.js в рамках лабораторной работы WT-11",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="ru">
      <body>
        <header className="site-header">
          <Link className="brand" href="/">
            Web<span>Shop</span>
          </Link>

          <nav className="site-nav" aria-label="Навигация по сайту">
            <Link href="/">Главная</Link>
            <Link href="/about">О приложении</Link>
            <Link href="/products">Товары</Link>
            <Link href="/contacts">Контакты</Link>
          </nav>
        </header>

        {children}

        <footer className="site-footer">
          WT-11 · Next.js · Интернет-магазин · 2026
        </footer>
      </body>
    </html>
  );
}
