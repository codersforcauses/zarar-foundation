import { ChevronDown, ChevronRight } from "lucide-react";
import Link from "next/link";
import React, { useState } from "react";

interface NavDrawerLinkProps extends React.PropsWithChildren {
  label: string;
  isDropDown?: boolean;
  className?: string;
  href?: string;
}

export default function NavDrawerLink({
  label,
  isDropDown,
  href,
  children,
  className,
}: NavDrawerLinkProps) {
  const [isOpen, setIsOpen] = useState(false);

  function formatSideChevron(): React.ReactElement {
    if (isOpen)
      return (
        <ChevronDown
          className="self-start justify-self-end"
          strokeWidth={1.75}
        />
      );
    return <ChevronRight className="self-start" strokeWidth={1.75} />;
  }
  return (
    <>
      <div
        onClick={() => setIsOpen(!isOpen)}
        className={`border-b-line flex cursor-pointer justify-between border-b p-2 ${className} hover:bg-sage transition`}
      >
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
          <div>{label}</div>
        </Link>
        {isDropDown && formatSideChevron()}
      </div>
      {isOpen && <div className="ml-2"> {children} </div>}
    </>
  );
}
