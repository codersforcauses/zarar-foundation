import DropDownLink from "./DropDownLink";
import MobileDrawer from "./MobileDrawer";
import NavLink from "./NavLink";

export default function NavBar() {
  return (
    <nav className="sticky top-0 left-0 z-10 flex w-full justify-between bg-white p-6 font-serif">
      <MobileDrawer />
      <p className="py-2"> LOGO </p>
      <div className="hidden py-2 lg:block">
        <div className="flex flex-row items-center justify-between space-x-6">
          <NavLink label="Projects" isDropDown={false} />
          <NavLink label="News & Events" isDropDown={false} />
          <NavLink label="Get Involved" isDropDown={false} />
          <NavLink label="Contact" isDropDown={false} />
          <NavLink label="About Us" isDropDown>
            <DropDownLink label="this is a link" />
            <DropDownLink label="this is another link" />
          </NavLink>
        </div>
      </div>
      <a href="#" className="bg-gold rounded-xl px-4 py-2 text-black">
        Donate
      </a>
    </nav>
  );
}
