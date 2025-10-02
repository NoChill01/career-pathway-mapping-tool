import { render, screen, cleanup } from '@testing-library/react';
import LoginButton from '../../src/components/LoginButton';
import Cookies from 'js-cookie';
import { handleLogout } from '../../src/routes';
import userEvent from '@testing-library/user-event';

vi.mock('js-cookie');

vi.mock('../../src/routes', () => ({
    handleLogout: vi.fn(),
}));

describe('LoginButton', () => {
    beforeEach(() => {
        vi.clearAllMocks();
    });

    afterEach(() => {
        cleanup();
    });

    it('should render the login button when there are no session token', () => {
        Cookies.get = vi.fn().mockReturnValue(undefined);
        render(<LoginButton onClick={() => {}} loginButtonRef={{ current: null }} />);
        const loginButton = screen.getByRole('button', { name: /Admin Login/i });
        expect(loginButton).toBeInTheDocument();
        expect(loginButton).toHaveTextContent(/Admin Login/i);

        const logoutButton = screen.queryByRole('button', { name: /Logout/i });
        expect(logoutButton).not.toBeInTheDocument();
    });

    it('should render the logout button when there is a session token', () => {
        Cookies.get = vi.fn().mockReturnValue('adminSessionToken');
        render(<LoginButton onClick={() => {}} loginButtonRef={{ current: null }} />);
        const logoutButton = screen.getByRole('button', { name: /Logout/i });
        expect(logoutButton).toBeInTheDocument();
        expect(logoutButton).toHaveTextContent('Logout');

        const loginButton = screen.queryByRole('button', { name: /Admin Login/i });
        expect(loginButton).not.toBeInTheDocument();
    });

    it('should call the onClick function when the Login Button is clicked', async () => {
        const onClick = vi.fn();
        const user = userEvent.setup();
        Cookies.get = vi.fn().mockReturnValue(undefined);
        render(<LoginButton onClick={onClick} loginButtonRef={{ current: null }} />);
        const loginButton = screen.getByRole('button', { name: /Admin Login/i });
        await user.click(loginButton);
        expect(onClick).toHaveBeenCalled(); 
    });

    it('should call the handleLogout function when the Logout Button is clicked', async () => {
        const mockHandleLogout = vi.fn();
        vi.mocked(handleLogout).mockImplementation(mockHandleLogout);
        const user = userEvent.setup();

        Cookies.get = vi.fn().mockReturnValue('adminSessionToken');
        render(<LoginButton onClick={() => {}} loginButtonRef={{ current: null }} />);
        const logoutButton = screen.getByRole('button', { name: /Logout/i });
        await user.click(logoutButton);
        expect(mockHandleLogout).toHaveBeenCalled();
    });
});