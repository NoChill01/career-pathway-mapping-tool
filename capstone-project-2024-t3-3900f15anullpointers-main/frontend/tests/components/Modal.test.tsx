import { render, screen } from '@testing-library/react';
import Modal from '../../src/components/Modal';
import userEvent from '@testing-library/user-event';

describe('Modal', () => {
    it('should not render if show is false', () => {
        render(<Modal show={false} onClose={() => {}}>{<div>Test</div>}</Modal>);
        expect(screen.queryByText('Test')).toBeNull();
    });

    it('should render if show is true', () => {
        render(<Modal show={true} onClose={() => {}}>{<div>Test</div>}</Modal>);
        expect(screen.getByText('Test')).toBeInTheDocument();
    });

    it('should render multiple children', () => {
        render(<Modal show={true} onClose={() => {}}>
            <div>Test1</div>
            <div>Test2</div>
        </Modal>);
        expect(screen.getByText('Test1')).toBeInTheDocument();
        expect(screen.getByText('Test2')).toBeInTheDocument();
    });

    it('should call onClose when close button is clicked', () => {
        const onClose = vi.fn();
        render(<Modal show={true} onClose={onClose}>{<div>Test</div>}</Modal>);
        screen.getByText('×').click();
        expect(onClose).toHaveBeenCalled();
    });

    it('should call onClose when clicked outside', async () => {
        const onClose = vi.fn();
        const user = userEvent.setup();
        render(<Modal show={true} onClose={onClose}>{<div>Test</div>}</Modal>);
        await user.pointer({ keys: '[MouseLeft]', target: document.body });

        expect(onClose).toHaveBeenCalled();
    });

    it('should not call onClose when clicked inside', async () => {
        const onClose = vi.fn();
        const user = userEvent.setup();
        render(<Modal show={true} onClose={onClose}>{<div>Test</div>}</Modal>);
        await user.pointer({ keys: '[MouseLeft]', target: screen.getByText('Test') });

        expect(onClose).not.toHaveBeenCalled();
    });


})