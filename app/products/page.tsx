import type { Product } from "../../lib/products";
import ProductCard from "../components/ProductCard";

export const dynamic = "force-dynamic";

const baseUrl = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";

async function getProducts(): Promise<Product[]> {
  const response = await fetch(`${baseUrl}/api/products`, {
    cache: "no-store",
  });

  if (!response.ok) {
    throw new Error(`Не удалось получить товары: ${response.status}`);
  }

  return response.json();
}

export const metadata = {
  title: "Товары — Web-технологии",
};

export default async function Products() {
  const products = await getProducts();

  return (
    <main className="page">
      <section className="hero hero--compact">
        <p className="eyebrow">Страница /products</p>
        <h1>Товары</h1>
        <p className="lead">
          Данные получены на сервере из API-маршрута /api/products.
        </p>
      </section>

      <section className="product-grid">
        {products.map((product) => (
          <ProductCard
            key={product.id}
            id={product.id}
            name={product.name}
            price={product.price}
            category={product.category}
            description={product.description}
            isAvailable={product.isAvailable}
          />
        ))}
      </section>
    </main>
  );
}
