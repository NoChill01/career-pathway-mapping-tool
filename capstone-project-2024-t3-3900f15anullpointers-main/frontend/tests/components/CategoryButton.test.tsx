import { render, screen } from '@testing-library/react';
import CategoryButton from '../../src/components/CategoryButton';
import { handleCategoryParams } from '../../src/routes';
import userEvent from '@testing-library/user-event';

vi.mock('../../src/routes', () => ({
    handleCategoryParams: vi.fn(),
}));


describe('CategoryButton', () => {
    it('should render a button with the given text', () => {
        render(<CategoryButton text="Test" category=''/>);
        const button = screen.getByRole('button');
        expect(button).toBeInTheDocument();
        expect(button).toHaveTextContent('Test');
    });

    it('should call the handleCategoryParams with the given category when it is clicked', async () => {
        const user = userEvent.setup();
        render(<CategoryButton text="Test" category='test'/>);

        const button = screen.getByRole('button');
        await user.click(button);

        expect(handleCategoryParams).toHaveBeenCalledWith('test');
    })
})