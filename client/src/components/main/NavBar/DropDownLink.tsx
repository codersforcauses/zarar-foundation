"use client";

import { Url } from "next/dist/shared/lib/router/router";
import Link from "next/link";

interface DropDownLinkProps {
  label: string;
  href?: Url;
  onClick?: () => void;
}

export default function DropDownLink({
  label,
  href,
  onClick,
}: DropDownLinkProps) {
  return (
    <Link
      className="hover:bg-line cursor-pointer bg-white p-4 transition"
      onClick={onClick}
      href={href ? href : ""}
    >
      {label}
    </Link>
  );
}
