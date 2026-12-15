"use client";

import { ChevronDown } from "lucide-react";
import { Url } from "next/dist/shared/lib/router/router";
import Link from "next/link";
import { useState } from "react";

interface NavLinkProps extends React.PropsWithChildren {
  label: string;
  isDropDown: boolean;
  href?: Url;
}

export default function NavLink({
  label,
  isDropDown,
  href,
  children,
}: NavLinkProps) {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <div className="flex-col">
      <Link
        className="cursor-pointer"
        onClick={
          isDropDown
            ? () => {
                setIsOpen(!isOpen);
              }
            : () => {}
        }
        href={href ? href : ""}
      >
        <div className="flex">
          {label}
          {isDropDown && <ChevronDown size={20} className="mt-0.5" />}
        </div>
      </Link>
      {isOpen && (
        <div className="fixed my-2 -ml-1 flex flex-col bg-green-200">
          {children}
        </div>
      )}
    </div>
  );
}
