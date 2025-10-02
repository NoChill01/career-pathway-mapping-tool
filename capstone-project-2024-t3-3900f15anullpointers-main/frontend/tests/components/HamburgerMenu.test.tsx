import { render, screen } from '@testing-library/react'
import HamburgerMenu from '../../src/components/HamburgerMenu'
import userEvent from '@testing-library/user-event';

describe('HamburgerMenu', () => {
    it('should render the hamburger menu', () => {
        render(<HamburgerMenu onCategorySideBarClick={() => {}} hamburgerMenuRef={{ current: null }} />);

        const hamburgerMenu = screen.getByTestId('hamburger-menu');
        expect(hamburgerMenu).toBeInTheDocument();

        const hamburgerMenuBars = screen.getAllByRole('presentation');
        expect(hamburgerMenuBars).toHaveLength(3);

    });

    it('should call the onCategorySideBarClick function when it clicked', async () => {
        const onClick = vi.fn();
        const user = userEvent.setup();
    
        render(<HamburgerMenu onCategorySideBarClick={onClick} hamburgerMenuRef={{ current: null }} />);

        const hamburgerMenu = screen.getByTestId('hamburger-menu');
        await user.click(hamburgerMenu);

        expect(onClick).toHaveBeenCalled();

    })
});