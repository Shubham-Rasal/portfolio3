import type { ReadingCategory } from "../../data/reading";

type Props = {
  categories: ReadingCategory[];
};

export default function ReadingPageContent({ categories }: Props) {
  return (
    <div className="parts">
      {categories.map((cat) => (
        <section key={cat.id} className="part" aria-labelledby={`cat-${cat.id}`}>
          <header>
            <h2 id={`cat-${cat.id}`} className="part-name">
              {cat.title}
            </h2>
            {cat.subtitle ? <p className="muted mt-2 text-[19px]">{cat.subtitle}</p> : null}
          </header>

          <ul className="grid gap-6">
            {cat.items.map((item) => (
              <li key={`${cat.id}-${item.title}`} className="grid gap-x-8 sm:grid-cols-[minmax(0,1fr)_auto]">
                <h3>{item.title}</h3>
                <p className="muted max-w-[33em] text-pretty sm:col-start-1">{item.hook}</p>
                <div className="lw-sans flex flex-wrap gap-x-4 text-[15px] sm:col-start-2 sm:row-start-1 sm:justify-end sm:self-baseline">
                  {item.links.map((link) => (
                    <a
                      key={link.href + link.label}
                      href={link.href}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="py-1 leading-normal"
                    >
                      {link.label}
                    </a>
                  ))}
                </div>
              </li>
            ))}
          </ul>
        </section>
      ))}
    </div>
  );
}
