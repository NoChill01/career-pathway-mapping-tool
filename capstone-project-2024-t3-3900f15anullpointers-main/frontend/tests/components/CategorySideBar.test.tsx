import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import CategorySideBar from '../../src/components/CategorySideBar';

describe('CategorySideBar', () => {

    it('should close the sidebar when clicking outside the sidebar', async () => {
        const onClose = vi.fn();
        const user = userEvent.setup();

        render(<CategorySideBar onClose={onClose} exceptions={[{ current: null }]} />);

        const buttons = screen.getAllByRole('button');

        for (const button of buttons) {
            await user.pointer({ keys: '[MouseLeft]', target: button });
            expect(onClose).not.toHaveBeenCalled();
        }

        await user.pointer({ keys: '[MouseLeft]', target: document.body });
        expect(onClose).toHaveBeenCalled();
    });
});