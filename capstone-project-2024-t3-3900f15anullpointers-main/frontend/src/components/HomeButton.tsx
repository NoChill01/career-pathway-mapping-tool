import React from "react";
import home from '../resources/Logo.png';
import { handleHomeRoute } from "../routes";

// Button to go back to the home/landing page
const HomeButton: React.FC = () => {
    return (
        <div data-testid="home" className="flex flex-row items-center gap-2 pr-2 rounded-md cursor-pointer" onClick={handleHomeRoute}>
            <img className="w-12 h-12 sm:w-16 sm:h-16 transform transition-transform duration-300 hover:scale-110" src={home} alt="Home" />
            <h1 className='text-xl sm:text-2xl md:text-3xl font-bold flex-grow text-center text-textColor'>
                Energy Career Pathway
            </h1>
        </div>
    );
}

export default HomeButton;
