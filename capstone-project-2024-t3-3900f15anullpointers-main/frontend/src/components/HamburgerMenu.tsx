import React from 'react';

// Hamburger menu to open category sidebar
interface HamburgerMenuProps {
  onCategorySideBarClick: () => void;
  hamburgerMenuRef: React.RefObject<HTMLDivElement>;
}

const HamburgerMenu: React.FC<HamburgerMenuProps> = ({onCategorySideBarClick, hamburgerMenuRef}) => {
  return (
    <div data-testid="hamburger-menu"  className="flex flex-col justify-around w-9 h-8 sm:w-10 sm:h-10 cursor-pointer group transform transition-transform duration-300 hover:scale-110" ref={hamburgerMenuRef} onClick={onCategorySideBarClick}>
      <div role='presentation' className="w-full h-1 bg-hamGray rounded group-hover:bg-hamGrayHover group-active:bg-hamGrayActive"></div>
      <div role='presentation' className="w-full h-1 bg-hamGray rounded group-hover:bg-hamGrayHover group-active:bg-hamGrayActive"></div>
      <div role='presentation' className="w-full h-1 bg-hamGray rounded group-hover:bg-hamGrayHover group-active:bg-hamGrayActive"></div>
    </div>
  );
}

export default HamburgerMenu;