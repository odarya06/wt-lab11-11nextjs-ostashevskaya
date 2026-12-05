export type Product = {
  id: number;
  name: string;
  price: number;
  category: string;
  description: string;
  isAvailable: boolean;
};

export const products: Product[] = [
  {
    id: 1,
    name: "Ноутбук Lenovo ThinkPad E14",
    price: 2899,
    category: "Компьютеры",
    description: "14-дюймовый ноутбук для офисной работы: Core i5, 16 ГБ ОЗУ, SSD 512 ГБ.",
    isAvailable: true,
  },
  {
    id: 2,
    name: "Беспроводная мышь Logitech M185",
    price: 79,
    category: "Аксессуары",
    description: "Компактная беспроводная мышь с USB-приёмником.",
    isAvailable: true,
  },
  {
    id: 3,
    name: "Клавиатура Logitech K120",
    price: 39.9,
    category: "Аксессуары",
    description: "Проводная клавиатура с защитой от брызг.",
    isAvailable: true,
  },
  {
    id: 4,
    name: "Монитор Dell UltraSharp 27",
    price: 1099,
    category: "Компьютеры",
    description: "IPS-монитор 27 дюймов, разрешение QHD, подключение USB-C.",
    isAvailable: false,
  },
  {
    id: 5,
    name: "Офисное кресло ErgoLine Comfort",
    price: 529,
    category: "Мебель",
    description: "Эргономичное кресло с регулировкой высоты и поддержкой поясницы.",
    isAvailable: true,
  },
  {
    id: 6,
    name: "Бумага офисная А4, 500 листов",
    price: 12.9,
    category: "Расходники",
    description: "Белая офисная бумага плотностью 80 г/м².",
    isAvailable: true,
  },
];
