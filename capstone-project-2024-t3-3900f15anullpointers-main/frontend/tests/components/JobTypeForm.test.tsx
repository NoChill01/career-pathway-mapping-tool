import { render, screen, cleanup } from '@testing-library/react';
import JobTypeForm from '../../src/components/forms/JobTypeForm';
import Cookies from 'js-cookie';
import userEvent from '@testing-library/user-event';

describe('JobTypeForm', () => {
    beforeEach(() => { 
        vi.clearAllMocks();
    });

    afterEach(() => {
        cleanup();
    });

    vi.mock('js-cookie');

    const renderJobTypeForm = async (editable: boolean, formType: string) => {
        Cookies.get.mockReturnValue(editable ? 'adminSessionToken' : undefined);
        render(<JobTypeForm editable={editable} id={undefined} setEditable={() => {}} formType={formType} handleFunctionStates={{}} setRequired={() => {}} />);
        return {
            jobTypeDescInput: screen.getByLabelText(/Job Type Description/i)
        }
    };

    it('should render all fields as disabled when form is noneditable', async () => {
        const { jobTypeDescInput } = await renderJobTypeForm(false, 'view');
        expect(jobTypeDescInput).toBeDisabled();
    });

    it('should render all fields as enabled when form is editable', async () => {
        const { jobTypeDescInput } = await renderJobTypeForm(true, 'add');
        expect(jobTypeDescInput).toBeEnabled();
    });

    it('should allow the job type description to be changed', async () => {
        const user = userEvent.setup();
        const { jobTypeDescInput } = await renderJobTypeForm(true, 'add');
        const newJobTypeDesc = 'New Job Type Description';
        await user.type(jobTypeDescInput, newJobTypeDesc);
        expect(jobTypeDescInput).toHaveValue(newJobTypeDesc);
    });
});
