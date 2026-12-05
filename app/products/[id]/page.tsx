import Link from "next/link";
import { notFound } from "next/navigation";
import type { Product } from "../../../lib/products";

export const dynamic = "force-dynamic";

const baseUrl = process.env.NEXT_PUBLIC_SITE_URL ?? "http://localhost:3000";

async function getProduct(id: string): Promise<Product | undefined> {
  const response = await fetch(`${baseUrl}/api/products`, {
    cache: "no-store",
  });

  if (!response.ok) {
    return undefined;
  }

  const products: Product[] = await response.json();

  return products.find((product) => String(product.id) === id);
}

type ProductPageProps = {
  params: Promise<{ id: string }>;
};

export default async function ProductPage({ params }: ProductPageProps) {
  const { id } = await params;
  const product = await getProduct(id);

  if (!product) {
    notFound();
  }

  return (
    <main className="page">
      <section className="hero hero--compact">
        <p className="eyebrow">Динамический маршрут /products/{product.id}</p>
        <h1>{product.name}</h1>
        <p className="lead">{product.description}</p>
      </section>

      <section className="panel product-detail">
        <dl className="contacts">
          <div>
            <dt>Категория</dt>
            <dd>{product.category}</dd>
          </div>
          <div>
            <dt>Цена</dt>
            <dd>{product.price} BYN</dd>
          </div>
          <div>
            <dt>Наличие</dt>
            <dd>{product.isAvailable ? "В наличии" : "Нет в наличии"}</dd>
          </div>
          <div>
            <dt>Идентификатор</dt>
            <dd>{product.id}</dd>
          </div>
        </dl>

        <Link className="button button--secondary" href="/products">
          Назад к товарам
        </Link>
      </section>
    </main>
  );
}
