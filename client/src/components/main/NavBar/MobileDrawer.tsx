"use client";

import { X } from "lucide-react";
import { useState } from "react";

import NavDrawerLink from "./NavDrawerLink";

export default function MobileDrawer() {
  const [isOpen, setIsOpen] = useState(false);
  return (
    <div className="py-2 lg:hidden">
      {/* Mobile menu icon */}
      <button
        className="mr-15 cursor-pointer"
        onClick={() => {
          setIsOpen(true);
        }}
      >
        <svg
          xmlns="http://www.w3.org/2000/svg"
          width="29"
          height="20"
          viewBox="0 0 29 20"
          fill="none"
        >
          <path
            d="M1 10H28M1 1H28M1 19H28"
            strokeWidth="2"
            strokeLinecap="round"
            strokeLinejoin="round"
            stroke="black"
          />
        </svg>
      </button>
      {isOpen && (
        <div className="fixed inset-0 z-50 flex items-center justify-center bg-black/50 transition">
          <div className="fixed top-0 left-0 flex h-full w-[70%] flex-col bg-white p-2 text-lg text-black transition md:text-xl">
            <button
              className="cursor-pointer self-end py-2"
              onClick={() => {
                setIsOpen(false);
              }}
            >
              <X size={20} strokeWidth={1.75} />
            </button>
            <hr className="text-line" />
            <NavDrawerLink label="Home" href="#" />
            <NavDrawerLink label="Projects" href="#" />
            <NavDrawerLink label="News & Events" href="#" />
            <NavDrawerLink label="Get Involved" href="#" />
            <NavDrawerLink label="About Us" href="#" isDropDown>
              <NavDrawerLink label="this is a link" href="#" />
              <NavDrawerLink label="this is another link" href="#" />
            </NavDrawerLink>
            <NavDrawerLink label="Contact" href="#" />
          </div>
        </div>
      )}
    </div>
  );
}
