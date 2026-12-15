import DropDownLink from "./DropDownLink";
import MenuDropDown from "./MenuDropDown";
import MobileDrawer from "./MobileDrawer";

export default function NavBar() {
  return (
    <nav className="sticky top-0 left-0 z-10 flex w-full justify-between bg-white p-6">
      <MobileDrawer />
      <p className="py-2"> LOGO </p>
      <div className="hidden py-2 lg:block">
        <div className="flex flex-row items-center justify-between space-x-6">
          <a href="#">Projects</a>
          <a href="#"> News & Events </a>
          <a href="#"> Get Involved </a>
          <a href="#"> Contact </a>
          <MenuDropDown header="About Us">
            <DropDownLink label="this is a link" />
            <DropDownLink label="this is another link" />
          </MenuDropDown>
        </div>
      </div>
      <a href="#" className="rounded-xl bg-yellow-500 px-4 py-2">
        Donate
      </a>
    </nav>
  );
}
