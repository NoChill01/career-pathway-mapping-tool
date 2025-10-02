import React, { useState } from 'react';
import useClickOutside from '../hooks/useClickOutside';
import { handleLoginPOST } from '../routes/';

// Creates a sidebar where user can enter username and password
interface LoginSideBarProps {
    onClose: () => void;
    exceptions: [React.RefObject<HTMLElement>];
}

const LoginSideBar: React.FC<LoginSideBarProps> = ({ onClose, exceptions }) => {
    const loginSidebarRef = React.useRef<HTMLDivElement>(null);
    useClickOutside(loginSidebarRef, exceptions, onClose);

    const [username, setUsername] = useState<string>('');
    const [password, setPassword] = useState<string>('');

    // Handle form submission
    const handleSubmit = async (e: React.FormEvent<HTMLFormElement>) => {
        e.preventDefault();
        handleLoginPOST(username, password);
    };

    return (
        <div className='flex flex-col gap-10 p-10 bg-bgGray bg-opacity-90 border border-black rounded-l-md h-full w-full' ref={loginSidebarRef}>
            <h1 className='text-textColor text-3xl font-bold text-center'>Login</h1>
            <form className='flex flex-col gap-5' onSubmit={handleSubmit}>
                <div>
                    <label htmlFor="username"  className='text-textColor text-xl'>Username</label>
                    <input
                        className='p-3 w-full border border-black rounded-md text-black'
                        id = 'username'
                        type='text'
                        placeholder='Username'
                        onChange={e => setUsername(e.target.value)}
                    />
                </div>
                <div>
                    <label htmlFor="password" className='text-textColor text-xl'>Password</label>
                    <input
                        className='p-3 w-full border border-black rounded-md text-black'
                        id = 'password'
                        type='password'
                        placeholder='Password'
                        onChange={e => setPassword(e.target.value)}
                    />
                </div>
                <button className='p-3 bg-buttonGreen rounded-md' type='submit'>Login</button>
            </form>
        </div>
    );
}




export default LoginSideBar;