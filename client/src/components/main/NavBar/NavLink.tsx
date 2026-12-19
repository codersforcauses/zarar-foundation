"use client";

import { ChevronDown } from "lucide-react";
import { Url } from "next/dist/shared/lib/router/router";
import Link from "next/link";
import { useState } from "react";

interface NavLinkProps extends React.PropsWithChildren {
  label: string;
  isDropDown?: boolean;
  href?: Url;
  className?: string;
  onClick?: () => void;
}

export default function NavLink({
  label,
  isDropDown,
  href,
  className,
  children,
}: NavLinkProps) {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <div className={`flex-col ${className}`}>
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
          {isDropDown && <ChevronDown size={20} className="mt-1" />}
        </div>
      </Link>
      {isOpen && (
        <div className="fixed my-2 -ml-1 flex w-48 flex-col bg-white p-2 text-wrap">
          {children}
        </div>
      )}
    </div>
  );
}
