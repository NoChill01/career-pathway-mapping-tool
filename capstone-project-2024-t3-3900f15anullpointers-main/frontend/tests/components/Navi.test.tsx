import { cleanup, render, screen } from '@testing-library/react';
import Navi from '../../src/components/Navi';

describe('Navi', () => {
    beforeEach(() => {
        vi.clearAllMocks();
    });

    afterEach(() => {
        cleanup();
    });

    it('should render the navi bar with HamburgerMenu, HomeButton, LoginButton when not login', () => {
        render(<Navi onAdminLoginClick={() => {}} onCategorySideBarClick={() => {}} loginButtonRef={{ current: null }} hamburgerMenuRef={{ current: null }} sessionToken={undefined}/>);

        const hamburgerMenu = screen.getByTestId('hamburger-menu');
        expect(hamburgerMenu).toBeInTheDocument();

        const homeButton = screen.getByRole('img');
        expect(homeButton).toBeInTheDocument();

        const loginButton = screen.getByRole('button');
        expect(loginButton).toBeInTheDocument();
        expect(loginButton).toHaveTextContent('Admin Login');
    });

    it('should render the navi bar with HamburgerMenu, HomeButton, PendingButton, LogoutButton when login', () => {
        render(<Navi onAdminLoginClick={() => {}} onCategorySideBarClick={() => {}} loginButtonRef={{ current: null }} hamburgerMenuRef={{ current: null }} sessionToken='token'/>);
        const hamburgerMenu = screen.getByTestId('hamburger-menu');
        expect(hamburgerMenu).toBeInTheDocument();

        const homeButton = screen.getByTestId('home');
        expect(homeButton).toBeInTheDocument();

        const pendingButton = screen.getByTestId('pending-job');
        expect(pendingButton).toBeInTheDocument();


        const logoutButton = screen.getByRole('button');
        expect(logoutButton).toBeInTheDocument();
        
    })
});