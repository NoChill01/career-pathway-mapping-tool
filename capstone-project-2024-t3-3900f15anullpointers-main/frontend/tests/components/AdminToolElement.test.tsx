import { render, screen } from '@testing-library/react'
import AdminToolElement from '../../src/components/AdminToolElement'
import userEvent from '@testing-library/user-event';

describe('AdminToolElement', () => {
    it('should render with given image and alt text', () => {
        render(<AdminToolElement onClick={() => {}} image_ATB="test.png" image_ATB_alt="Test" />);
        expect(screen.getByAltText('Test')).toBeInTheDocument();
        const image = screen.getByRole('img');
        expect(image).toBeInTheDocument();
        expect(image).toHaveAttribute('src', 'test.png');
    });

    it('should call onClick when image is clicked', async () => {
        const onClick = vi.fn();
        const user = userEvent.setup();
        render(<AdminToolElement onClick={onClick} image_ATB="test.png" image_ATB_alt="Test" />);
        const image = screen.getByRole('img');
        await user.click(image);
        expect(onClick).toHaveBeenCalled();
    });
});