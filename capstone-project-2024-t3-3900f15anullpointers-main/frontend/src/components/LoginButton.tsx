import React from 'react';
import Cookies from 'js-cookie';
import { handleLogout } from '../routes';

// Login button in login form
interface LoginButtonProps {
    onClick: () => void;
    loginButtonRef: React.RefObject<HTMLDivElement>;
}

const LoginButton: React.FC<LoginButtonProps> = ({ onClick, loginButtonRef }) => {
    const adminSessionToken = Cookies.get('adminSessionToken');
    return (
        <div data-testid="button-container"  className='bg-buttonGreen hover:bg-buttonGreenHover active:bg-buttonGreenActive rounded-md transform transition-transform duration-300 hover:scale-110' ref={loginButtonRef}>
            {!adminSessionToken && (
                <button className="p-2 sm:p-3 text-xs sm:text-base md:text-lg" onClick={onClick} >Admin Login</button>
            )}
            {adminSessionToken && (
                <button className="p-2 sm:p-3 text-sm sm:text-base md:text-lg" onClick={() => {
                    handleLogout();
                }}>Logout</button>
            )}
        </div>
    );
}

export default LoginButton;
