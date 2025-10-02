import { render, screen, cleanup } from '@testing-library/react';
import LoginSideBar from '../../src/components/LoginSideBar';
import { handleLoginPOST } from '../../src/routes';
import userEvent from '@testing-library/user-event';

vi.mock('../../src/routes', () => ({
    handleLoginPOST: vi.fn(),
}));


describe('LoginSideBar', () => {
    beforeEach(() => {
        vi.clearAllMocks();
    });

    afterEach(() => {
        cleanup();
    });

    it('should render the login form with username and password', () => {
        render(<LoginSideBar onClose={() => {}} exceptions={[{ current: null }]} />);

        const usernameInput = screen.getByLabelText(/Username/i);
        expect(usernameInput).toBeInTheDocument();
        expect(usernameInput).toHaveAttribute('type', 'text');
        
        const passwordInput = screen.getByLabelText(/Password/i);
        expect(passwordInput).toBeInTheDocument();
        expect(passwordInput).toHaveAttribute('type', 'password');

        const loginButton = screen.getByRole('button', { name: /Login/i });
        expect(loginButton).toBeInTheDocument();
        expect(loginButton).toHaveAttribute('type', 'submit');
    });

    it('should call the handleSubmit Function when login button is clicked', async () => {
        const mockHandleLoginPOST  = vi.fn();
        vi.mocked(handleLoginPOST).mockImplementation(mockHandleLoginPOST);
        const user = userEvent.setup();

        render(<LoginSideBar onClose={() => {}} exceptions={[{ current: null }]} />);

        const usernameInput = screen.getByLabelText(/Username/i);
        await user.type(usernameInput, 'admin');

        const passwordInput = screen.getByLabelText(/Password/i);
        await user.type(passwordInput, 'password');

        const loginButton = screen.getByRole('button', { name: /Login/i });
        await user.click(loginButton);

        expect(mockHandleLoginPOST).toHaveBeenCalled();
    });

    it('should call the onClose function when the user clicks outside the login form', async () => {
        const onClose = vi.fn();
        const user = userEvent.setup();
        render(<LoginSideBar onClose={onClose} exceptions={[{ current: null }]} />);

        const loginSideBar = screen.getByRole('heading');
        await user.pointer({ keys: '[MouseLeft]', target: loginSideBar });

        expect(onClose).not.toHaveBeenCalled();

        const documentBody = document.body;
        await user.pointer({ keys: '[MouseLeft]', target: documentBody });

        expect(onClose).toHaveBeenCalled();
    });
})