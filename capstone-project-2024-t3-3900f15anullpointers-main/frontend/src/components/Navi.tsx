import React from "react";
import LoginButton from "./LoginButton";
import PendingJobButton from "./PendingJobButton";
import HomeButton from "./HomeButton";
import HamburgerMenu from "./HamburgerMenu";
import LightDarkModeButton from "./LightDarkModeButton";
import { toggleDarkMode } from "../utils/metaUtils";

// Navi component that displays the navigation bar at the top of the page
interface NaviProps {
    onAdminLoginClick: () => void;
    onCategorySideBarClick: () => void;
    loginButtonRef: React.RefObject<HTMLDivElement>;
    hamburgerMenuRef: React.RefObject<HTMLDivElement>;
    sessionToken: string | undefined;
    category: string;
    isDarkMode: boolean;
    setIsDarkMode: React.Dispatch<React.SetStateAction<boolean>>;
}

const Navi: React.FC<NaviProps> = ({onAdminLoginClick, onCategorySideBarClick, loginButtonRef, hamburgerMenuRef, sessionToken, category, isDarkMode, setIsDarkMode}) => {
    return (
        <div className="flex items-center h-[100%] bg-bgGreen text-white">
            <div className="flex flex-row items-center justify-between w-full px-4 sm:px-6 lg:px-10">
                <div className="flex flex-row items-center gap-5">
                    <HamburgerMenu onCategorySideBarClick={onCategorySideBarClick} hamburgerMenuRef={hamburgerMenuRef} />
                    <HomeButton />
                </div>

                <div className="flex flex-row items-center gap-2 sm:gap-5">
                    <LightDarkModeButton isDarkMode={isDarkMode} onChange={()=>{toggleDarkMode(isDarkMode, setIsDarkMode)}}/>
                    {sessionToken && (<PendingJobButton />)}
                    <LoginButton onClick={onAdminLoginClick} loginButtonRef={loginButtonRef} />
                </div>
            </div>
        </div>
    );
}

export default Navi;
