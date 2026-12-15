"use client";

import { useState } from "react";

interface MenuDropDownProps extends React.PropsWithChildren {
  header: string;
}

export default function MenuDropDown({ header, children }: MenuDropDownProps) {
  const [isOpen, setIsOpen] = useState(false);

  return (
    <div className="flex-col">
      <button
        className="cursor-pointer"
        onClick={() => {
          setIsOpen(!isOpen);
        }}
      >
        {header}
      </button>
      {isOpen && (
        <div className="fixed my-2 -ml-1 flex flex-col bg-green-200">
          {children}
        </div>
      )}
    </div>
  );
}
