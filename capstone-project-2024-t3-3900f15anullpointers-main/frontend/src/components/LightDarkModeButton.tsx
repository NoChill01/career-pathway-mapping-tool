import React from "react";
import { DarkModeSwitch } from "react-toggle-dark-mode";

// Button to change between light and dark mode
interface LightDarkModeButtonProps {
    isDarkMode: boolean;
    onChange: () => void;
}

const LightDarkModeButton: React.FC<LightDarkModeButtonProps> = ({isDarkMode, onChange}) => {
    return (
        <div data-testid="light-dark-mode-button" className='p-1 bg-buttonGreen hover:bg-buttonGreenHover active:bg-buttonGreenActive rounded-full transform transition-transform duration-300 hover:scale-110'>
            <DarkModeSwitch
                checked={isDarkMode}
                onChange={onChange}
                size={29}
                sunColor="white"
                moonColor="white"
            />
        </div>
    )
}

export default LightDarkModeButton;