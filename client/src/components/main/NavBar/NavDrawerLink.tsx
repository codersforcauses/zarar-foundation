import { ChevronRight } from "lucide-react";
import { Url } from "next/dist/shared/lib/router/router";

import NavLink from "./NavLink";

interface NavDrawerLinkProps {
  label: string;
  href: Url;
}

export default function NavDrawerLink({ label, href }: NavDrawerLinkProps) {
  return (
    <div className="border-b-line flex cursor-pointer justify-between border-b py-2 hover:underline">
      <NavLink label={label} isDropDown={false} href={href} />
      <ChevronRight className="self-center" strokeWidth={1.75} />
    </div>
  );
}
