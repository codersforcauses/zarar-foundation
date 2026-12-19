"use client";
import Link from "next/link";

import MobileDrawer from "./MobileDrawer";
import NavDrawerLink from "./NavDrawerLink";
import NavLink from "./NavLink";

export default function NavBar() {
  return (
    <nav className="sticky top-0 left-0 z-10 flex max-h-24 w-full items-center justify-between bg-white px-6 py-4 font-serif">
      <MobileDrawer />
      <div className="text-forest mr-2 justify-items-center py-2">
        <p className="m-auto text-4xl leading-none">ZARAR</p>
        <p className="text-lg leading-tight">FOUNDATION</p>
      </div>
      <div className="hidden py-2 lg:block">
        <div className="flex flex-row items-center justify-between space-x-7 text-lg text-black">
          <NavLink
            label="Projects"
            isDropDown={false}
            className="hover:underline"
          />
          <NavLink
            label="News & Events"
            isDropDown={false}
            className="hover:underline"
          />
          <NavLink
            label="Get Involved"
            isDropDown={false}
            className="hover:underline"
          />
          <NavLink
            label="Contact"
            isDropDown={false}
            className="hover:underline"
          />
          <NavLink label="About Us" isDropDown className="hover:underline">
            <div className="fixed my-2 -ml-1 flex w-48 flex-col bg-white p-2 text-wrap">
              <NavDrawerLink label="this is a link" href="#" />
              <NavDrawerLink label="this is another link" href="#" />
            </div>
          </NavLink>
        </div>
      </div>
      <Link
        href="#"
        className="bg-gold rounded-xl px-4 py-2 text-black hover:underline"
      >
        Donate
      </Link>
    </nav>
  );
}
