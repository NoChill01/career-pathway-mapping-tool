import { render, screen } from '@testing-library/react';
import AddForm from '../../src/components/AddForm';
import Cookies from 'js-cookie';
import { toast } from 'react-toastify';
import React from 'react';
import user from '@testing-library/user-event';
import exp from 'constants';

vi.mock('js-cookie');

describe('AddForm', () => {

    it('should not render anything when show is false', () => {

        render(<AddForm show={false} onClose={() => {}} selectedCategory='sectors' formType='view' />);
        const formHeader = screen.queryByRole('heading', { name: /View Sector/i });

        expect(formHeader).not.toBeInTheDocument();
    });

    it('should render the form when show is true', () => {
        render(<AddForm show={true} onClose={() => {}} selectedCategory='sectors' formType='view' />);
        const formHeader = screen.queryByRole('heading', { name: /View Sector/i });

        expect(formHeader).toBeInTheDocument();
    });

    it('should render no button when standard user with formType view', () => {
        Cookies.get = vi.fn().mockReturnValue(undefined);
        const onClose = vi.fn();
        render(<AddForm show={true} onClose={onClose} selectedCategory='sectors' formType='view' />);

        const addButton = screen.queryByRole('button', { name: /Submit/i });
        const editButton = screen.queryByRole('button', { name: /Edit/i });
        const saveButton = screen.queryByRole('button', { name: /Save/i });
        const deleteButton = screen.queryByRole('button', { name: /Delete/i });
        const approveButton = screen.queryByRole('button', { name: /Approve/i });

        expect(addButton).not.toBeInTheDocument();
        expect(editButton).not.toBeInTheDocument();
        expect(saveButton).not.toBeInTheDocument();
        expect(deleteButton).not.toBeInTheDocument();
        expect(approveButton).not.toBeInTheDocument();

    });

    it('should render edit button and delete button when admin with formType view', () => {
        Cookies.get = vi.fn().mockReturnValue('adminSessionToken');
        const onClose = vi.fn();
        render(<AddForm show={true} onClose={onClose} selectedCategory='sectors' formType='view' />);

        const addButton = screen.queryByRole('button', { name: /Submit/i });
        const editButton = screen.queryByRole('button', { name: /Edit/i });
        const saveButton = screen.queryByRole('button', { name: /Save/i });
        const deleteButton = screen.queryByRole('button', { name: /Delete/i });
        const approveButton = screen.queryByRole('button', { name: /Approve/i });

        expect(editButton).toBeInTheDocument();
        expect(deleteButton).toBeInTheDocument();
        expect(addButton).not.toBeInTheDocument();
        expect(saveButton).not.toBeInTheDocument();
        expect(approveButton).not.toBeInTheDocument();
    });

    it('should render save button and delete button when admin with formType view and click on edit button', async () => {
        Cookies.get = vi.fn().mockReturnValue('adminSessionToken');
        user.setup();
        const onClose = vi.fn();
        render(<AddForm show={true} onClose={onClose} selectedCategory='sectors' formType='view' />);
        const editButton = screen.getByRole('button', { name: /Edit/i });

        await user.click(editButton);

        const addButton = screen.queryByRole('button', { name: /Submit/i });
        const saveButton = screen.queryByRole('button', { name: /Save/i });
        const deleteButton = screen.queryByRole('button', { name: /Delete/i });
        const approveButton = screen.queryByRole('button', { name: /Approve/i });

        expect(saveButton).toBeInTheDocument();
        expect(deleteButton).toBeInTheDocument();
        expect(editButton).not.toBeInTheDocument();
        expect(addButton).not.toBeInTheDocument();
        expect(approveButton).not.toBeInTheDocument();
    });

    it('should render add button when admin with formType add', () => {
        Cookies.get = vi.fn().mockReturnValue('adminSessionToken');
        const onClose = vi.fn();
        render(<AddForm show={true} onClose={onClose} selectedCategory='sectors' formType='add' />);
        
        const editButton = screen.queryByRole('button', { name: /Edit/i });
        const addButton = screen.queryByRole('button', { name: /Submit/i });
        const saveButton = screen.queryByRole('button', { name: /Save/i });
        const deleteButton = screen.queryByRole('button', { name: /Delete/i });
        const approveButton = screen.queryByRole('button', { name: /Approve/i });

        expect(addButton).toBeInTheDocument();
        expect(saveButton).not.toBeInTheDocument();
        expect(deleteButton).not.toBeInTheDocument();
        expect(editButton).not.toBeInTheDocument();
        expect(approveButton).not.toBeInTheDocument();
    });

    it('should render approve, edit, delete buttons when admin with formType approve', () => {
        Cookies.get = vi.fn().mockReturnValue('adminSessionToken');
        const onClose = vi.fn();
        render(<AddForm show={true} onClose={onClose} selectedCategory='sectors' formType='approve' />);
        
        const editButton = screen.queryByRole('button', { name: /Edit/i });
        const addButton = screen.queryByRole('button', { name: /Submit/i });
        const saveButton = screen.queryByRole('button', { name: /Save/i });
        const deleteButton = screen.queryByRole('button', { name: /Delete/i });
        const approveButton = screen.queryByRole('button', { name: /Approve/i });
        
        expect(deleteButton).toBeInTheDocument();
        expect(editButton).toBeInTheDocument();
        expect(approveButton).toBeInTheDocument();
        expect(addButton).not.toBeInTheDocument();
        expect(saveButton).not.toBeInTheDocument();
    });

    it('should render approve, save, delete buttons when admin with formType approve and click on edit button', async () => {
        Cookies.get = vi.fn().mockReturnValue('adminSessionToken');
        user.setup();
        const onClose = vi.fn();
        render(<AddForm show={true} onClose={onClose} selectedCategory='sectors' formType='approve' />);
        const editButton = screen.getByRole('button', { name: /Edit/i });

        await user.click(editButton);

        const addButton = screen.queryByRole('button', { name: /Submit/i });
        const saveButton = screen.queryByRole('button', { name: /Save/i });
        const deleteButton = screen.queryByRole('button', { name: /Delete/i });
        const approveButton = screen.queryByRole('button', { name: /Approve/i });
        
        expect(deleteButton).toBeInTheDocument();
        expect(saveButton).toBeInTheDocument();
        expect(approveButton).not.toBeInTheDocument();
        expect(addButton).not.toBeInTheDocument();
        expect(editButton).not.toBeInTheDocument();
    });

    it('should show nothing when user with formType approve or add', () => {
        Cookies.get = vi.fn().mockReturnValue(undefined);
        const onClose = vi.fn();
        render(<AddForm show={true} onClose={onClose} selectedCategory='jobroles' formType='approve' />);
        expect(screen.queryByTestId('approve-form')).not.toBeInTheDocument();
        
        // Test for formType 'add'
        render(<AddForm show={true} onClose={onClose} selectedCategory='jobroles' formType='add' />);
        expect(screen.queryByTestId('add-form')).not.toBeInTheDocument();
    });

    const categories = [
        { category: 'sectors', testId: 'sector-form' },
        { category: 'subsectors', testId: 'subsector-form' },
        { category: 'jobfamilies', testId: 'jobfamilies-form' },
        { category: 'functionalareas', testId: 'functionalareas-form' },
        { category: 'jobroles', testId: 'jobroles-form' },
        { category: 'jobdemands', testId: 'jobdemands-form' },
        { category: 'jobtypes', testId: 'jobtypes-form' },
        { category: 'pendings', testId: 'jobroles-form' },
        { category: 'invalid', testId: 'jobroles-form' },
    ];

    categories.forEach(({ category, testId }) => {
        it(`should render ${category} form when ${category} category is selected`, () => {
            render(<AddForm show={true} onClose={() => {}} selectedCategory={category} formType='view' />);
            const form = screen.getByTestId(testId);
            expect(form).toBeInTheDocument();
        });
    });

    it('should show the required fields modal when the form is submitted with missing required fields.', async () => {
        // Mocking the toast alert and Cookies.get
        toast.error = vi.fn();
        Cookies.get = vi.fn().mockReturnValue('adminSessionToken');
        
        user.setup();
        const onClose = vi.fn();
        render(<AddForm show={true} onClose={onClose} selectedCategory='sectors' formType='add' />);

        const addButton = screen.getByRole('button', { name: /Submit/i });

        await user.click(addButton);

        expect(toast.error).toHaveBeenCalledWith("Please fill in the all the required fields.");
    });

    it('should show the delete modal when the delete button is clicked', async () => {
        Cookies.get = vi.fn().mockReturnValue('adminSessionToken');
        user.setup();
        render(<AddForm show={true} onClose={() => {}} selectedCategory='sectors' formType='view' />);

        const deleteButton = screen.getByRole('button', { name: /Delete/i });
        
        await user.click(deleteButton);

        const deleteMessage = screen.getByText(/want to delete/i);
        expect(deleteMessage).toBeInTheDocument();
    });

    it('should show heading as "Add" when formType is add', () => {
        render(<AddForm show={true} onClose={() => {}} selectedCategory='sectors' formType='add' />);
        const formHeader = screen.getByRole('heading', { name: /Add /i });
        expect(formHeader).toBeInTheDocument();
    });

    it('should show heading as "View" when formType is view', () => {
        render(<AddForm show={true} onClose={() => {}} selectedCategory='sectors' formType='view' />);
        const formHeader = screen.getByRole('heading', { name: /View /i });
        expect(formHeader).toBeInTheDocument();
    });

    it('should show heading as "Approve" when formType is approve', () => {
        render(<AddForm show={true} onClose={() => {}} selectedCategory='sectors' formType='approve' />);
        const formHeader = screen.getByRole('heading', { name: /Approve /i });
        expect(formHeader).toBeInTheDocument();
    });

});