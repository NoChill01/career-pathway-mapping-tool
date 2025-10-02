import { render, screen } from '@testing-library/react';
import AddNewButton from '../../src/components/AddNewButton';
import Cookies from 'js-cookie';
import user from '@testing-library/user-event';

vi.mock('js-cookie');

describe('AddNewButton', () => {
    it('should render the button with "+ Add New {category}"', () => {
        render(<AddNewButton category="jobroles" onSuccess={() => {}} />);

        const button = screen.getByRole('button');
        expect(button).toBeInTheDocument();
        expect(button).toHaveTextContent('+ Add New Job Role');
    });

    it('should render the new form when clicking on the button', async () => {
        Cookies.get = vi.fn().mockReturnValue('adminSessionToken');
        user.setup();
        render(<AddNewButton category="jobroles" onSuccess={() => {}} />);

        const button = screen.getByRole('button');
        await user.click(button);

        const formHeader = screen.getByRole('heading', { name: /Add Job Role/i });
        expect(formHeader).toBeInTheDocument();
        expect(formHeader).toHaveTextContent('Add Job Role');
    });
})