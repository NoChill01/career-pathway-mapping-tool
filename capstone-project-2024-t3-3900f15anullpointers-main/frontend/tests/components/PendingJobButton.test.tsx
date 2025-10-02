import { render, screen, cleanup } from '@testing-library/react';
import PendingJobButton from '../../src/components/PendingJobButton';
import handleCategoryParams from '../../src/routes/handleCategoryParams';
import userEvent from '@testing-library/user-event';

vi.mock('../../src/routes/handleCategoryParams');


describe('PendingJobButton', () => {
    beforeEach(() => {
        vi.resetAllMocks();
    });

    afterEach(() => {
        cleanup();
    });

    it('should render the button', () => {
        render(<PendingJobButton />);
        expect(screen.getByTestId('pending-job')).toBeInTheDocument();
    });

    it('should call the handleCategoryParams with pendings argument when clicked', async () => {
        const user = userEvent.setup();
        render(<PendingJobButton />);
        await user.click(screen.getByRole('img'));
        expect(handleCategoryParams).toHaveBeenCalledWith('pendings');
    })
})