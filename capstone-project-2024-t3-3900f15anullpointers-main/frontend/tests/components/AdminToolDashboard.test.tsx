import { render, screen } from '@testing-library/react';
import AdminToolDashboard from '../../src/components/AdminToolDashboard';
import userEvent from '@testing-library/user-event';

describe('AdminTooDashboard', () => {
    const renderAdminToolDashboard = (
        onClose?: () => void,
        handleReturnButtonClick?: () => void,
        handleAddButtonClick?: () => void,
    ) => {
        render(
            <AdminToolDashboard
                handleReturnButtonClick={handleReturnButtonClick ? handleReturnButtonClick : () => {}}
                handleAddButtonClick={handleAddButtonClick ? handleAddButtonClick : () => {}}
                onClose={onClose ? onClose : () => {}}
                exceptions={[{ current: null }]} 
                handleDeleteButtonClick={ () => { } }
                handleAutoScrapeButtonClick={ () => { } }
                handleDownloadButtonClick={ () => { } }
                handleUploadButtonClick={{
                    fileInputRef: { current: null },
                    openFileBrowser: () => { },
                    handleFileChange: (e: React.ChangeEvent<HTMLInputElement>) => new Promise(() => { })
                }}
                selectedCategory={''}          
            />
        )
    }

    it('should render with the all the elements', () => {
        renderAdminToolDashboard();
        expect(screen.getAllByRole('img')).toHaveLength(6);

        const returnButton = screen.getByAltText('Return');
        expect(returnButton).toBeInTheDocument();

        const autoScrapeButton = screen.getByAltText('Auto Scrape');
        expect(autoScrapeButton).toBeInTheDocument();

        const downloadCSVButton = screen.getByAltText('Download CSV');
        expect(downloadCSVButton).toBeInTheDocument();

        const uploadCSVButton = screen.getByAltText('Upload CSV');
        expect(uploadCSVButton).toBeInTheDocument();

        const addButton = screen.getByAltText('Add');
        expect(addButton).toBeInTheDocument();

        const deleteButton = screen.getByAltText('Delete');
        expect(deleteButton).toBeInTheDocument();
    });

    it('should call onClose when clicking outside', async () => {
        const onClose = vi.fn();
        const user = userEvent.setup();
        renderAdminToolDashboard(onClose);
        await user.click(document.body);
        expect(onClose).toHaveBeenCalled();
    });

    it('should not call onClose when clicking inside the dashboard', async () => {
        const onClose = vi.fn();
        const handleReturnButtonClick = vi.fn();
        const user = userEvent.setup();
        renderAdminToolDashboard(onClose, handleReturnButtonClick);

        const addButton = screen.getByAltText('Add');
        await user.click(addButton);
        expect(onClose).not.toHaveBeenCalled();

        const deleteButton = screen.getByAltText('Delete');
        await user.click(deleteButton);
        expect(onClose).not.toHaveBeenCalled();

        const autoScrapeButton = screen.getByAltText('Auto Scrape');
        await user.click(autoScrapeButton);
        expect(onClose).not.toHaveBeenCalled();

        await user.click(document.body);
        expect(onClose).toHaveBeenCalled();
    });
    
    it('should call handleReturnButtonClick when return button is clicked', async () => {
        const handleReturnButtonClick = vi.fn();
        const user = userEvent.setup();
        renderAdminToolDashboard(undefined, handleReturnButtonClick);
        const returnButton = screen.getByAltText('Return');
        await user.click(returnButton);
        expect(handleReturnButtonClick).toHaveBeenCalled();
    });

    it('should call handleAddButtonClick when add button is clicked', async () => {
        const handleAddButtonClick = vi.fn();
        const user = userEvent.setup();
        renderAdminToolDashboard(undefined, undefined, handleAddButtonClick);
        const addButton = screen.getByAltText('Add');
        await user.click(addButton);
        expect(handleAddButtonClick).toHaveBeenCalled();
    });


});