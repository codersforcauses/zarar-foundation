"use client";

import { useState } from "react";

import DropDownLink from "./DropDownLink";
import NavLink from "./NavLink";

export default function MobileDrawer() {
  const [isOpen, setIsOpen] = useState(false);
  return (
    <div className="py-2 lg:hidden">
      <button
        className="mr-8 cursor-pointer"
        onClick={() => {
          setIsOpen(true);
        }}
      >
        MENU
      </button>
      {isOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50 transition-all">
          <div className="fixed top-0 left-0 flex h-full w-full flex-col bg-white p-6 md:w-[70%]">
            <NavLink label="Projects" isDropDown={false} />
            <NavLink label="News & Events" isDropDown={false} />
            <NavLink label="Get Involved" isDropDown={false} />
            <NavLink label="Contact" isDropDown={false} />
            <NavLink label="About Us" isDropDown>
              <DropDownLink label="this is a link" />
              <DropDownLink label="this is another link" />
            </NavLink>
            <button
              className="cursor-pointer"
              onClick={() => {
                setIsOpen(false);
              }}
            >
              close
            </button>
          </div>
        </div>
      )}
    </div>
  );
}
