import Link from "next/link";

interface CardButtonProps extends React.PropsWithChildren {
  /** When set, the button is a link (e.g. to the article page). */
  href?: string;
  /** Extra text for screen readers, e.g. the article title. */
  label?: string;
}

export default function CardButton({ children, href, label }: CardButtonProps) {
  const className =
    "mt-2 block w-full cursor-pointer border px-4 py-2 text-center";

  if (href) {
    return (
      <Link href={href} className={className}>
        {children /* More Info / Read More */}
        {label && <span className="sr-only">: {label}</span>}
      </Link>
    );
  }

  return <button className={className}>{children}</button>;
}
