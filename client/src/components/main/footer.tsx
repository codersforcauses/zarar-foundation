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
    <footer>
      <div>
        <p>ZARAR</p>
        <p>FOUNDATION</p>
      </div>

      <nav aria-label="Footer">
        {columns.map((column) => (
          <div key={column.heading}>
            <h2>{column.heading}</h2>
            <ul>
              {column.links.map((label, index) => (
                <li key={index}>
                  <Link href="#">{label}</Link>
                </li>
              ))}
            </ul>
          </div>
        ))}
      </nav>

      <p>Copyright, legal, acknowledgments, etc.</p>
    </footer>
  );
}
