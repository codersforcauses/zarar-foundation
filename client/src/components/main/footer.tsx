import Link from "next/link";

const columns = [
  {
    heading: "Projects",
    links: ["Link", "Link", "Link", "Link"],
  },
  {
    heading: "About & Contact",
    links: ["Link", "Link", "Link", "Link"],
  },
  {
    heading: "Policies",
    links: ["Link", "Link", "Link", "Link"],
  },
];

export default function Footer() {
  return (
    <footer className="bg-forest text-inverse grid grid-cols-1 gap-8 p-4 font-serif md:grid-cols-4">
      <div className="text-white">
        <p className="text-3xl leading-none">ZARAR</p>
        <p className="text-base leading-tight">FOUNDATION</p>
      </div>

      <nav
        aria-label="Footer"
        className="grid grid-cols-1 gap-8 md:col-span-3 md:grid-cols-3"
      >
        {columns.map((column) => (
          <div key={column.heading}>
            <h2 className="mb-2 text-base font-semibold text-white">
              {column.heading}
            </h2>
            <ul className="space-y-1 text-sm">
              {column.links.map((label, index) => (
                <li key={index}>
                  <Link href="#" className="hover:underline">
                    {label}
                  </Link>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </nav>

      <p className="text-sm md:col-span-4">
        Copyright, legal, acknowledgments, etc.
      </p>
    </footer>
  );
}
