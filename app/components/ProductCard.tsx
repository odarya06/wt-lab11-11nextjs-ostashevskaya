import Link from "next/link";

type ProductCardProps = {
  id: number;
  name: string;
  price: number;
  category: string;
  description: string;
  isAvailable: boolean;
};

export default function ProductCard({
  id,
  name,
  price,
  category,
  description,
  isAvailable,
}: ProductCardProps) {
  return (
    <article className="product-card">
      <div className="product-card__top">
        <span className="product-card__category">{category}</span>
        <span
          className={
            isAvailable ? "badge badge--available" : "badge badge--unavailable"
          }
        >
          {isAvailable ? "В наличии" : "Нет в наличии"}
        </span>
      </div>

      <h2>{name}</h2>
      <p className="product-card__description">{description}</p>
      <p className="product-card__price">{price} BYN</p>

      <Link className="button" href={`/products/${id}`}>
        Подробнее
      </Link>
    </article>
  );
}
