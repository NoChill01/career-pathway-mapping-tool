import { render, screen, cleanup } from '@testing-library/react';
import JobFamily from '../../src/components/forms/JobFamily';
import Cookies from 'js-cookie';
import userEvent from '@testing-library/user-event';

describe('JobFamily', () => {

    beforeEach(() => { 
        vi.clearAllMocks();
    });

    afterEach(() => {
        cleanup();
    });

    vi.mock('js-cookie');

    const renderJobFamilyForm = async (editable: boolean, formType: string) => {
        Cookies.get.mockReturnValue(editable ? 'adminSessionToken' : undefined);
        render(<JobFamily editable={editable} id={undefined} setEditable={() => {}} formType={formType} handleFunctionStates={{}} setRequired={() => {}} />);
        return {
            jobFamilyNameInput: screen.getByLabelText(/Job Family Name/i),
            jobFamilyDescInput: screen.getByLabelText(/Job Family Description/i),
            functionalAreaSelect: screen.getByLabelText(/Functional Areas/i),
            jobRoleSelect: screen.getByLabelText(/Relevant Job Roles/i)
        }
    };

    it('should render all fields as disabled when form is noneditable', async () => {
        const { jobFamilyNameInput, jobFamilyDescInput, functionalAreaSelect, jobRoleSelect } = await renderJobFamilyForm(false, 'view');
        expect(jobFamilyNameInput).toBeDisabled();
        expect(jobFamilyDescInput).toBeDisabled();
        expect(functionalAreaSelect).toBeDisabled(); 
        expect(jobRoleSelect).toBeDisabled();
    });

    it('should render all fields as enabled when form is editable', async () => {
        const { jobFamilyNameInput, jobFamilyDescInput, functionalAreaSelect, jobRoleSelect } = await renderJobFamilyForm(true, 'add');
        expect(jobFamilyNameInput).toBeEnabled();
        expect(jobFamilyDescInput).toBeEnabled();
        expect(functionalAreaSelect).toBeEnabled(); 
        expect(jobRoleSelect).toBeEnabled();
    });


    it('should allow the job family name to be changed', async () => {
        const user = userEvent.setup();
        const { jobFamilyNameInput } = await renderJobFamilyForm(true, 'add');
        const newJobFamilyName = 'New Job Family Name';
        await user.type(jobFamilyNameInput, newJobFamilyName);
        expect(jobFamilyNameInput).toHaveValue(newJobFamilyName);
    });

    it('should allow the job family description to be changed', async () => {
        const user = userEvent.setup();
        const { jobFamilyDescInput } = await renderJobFamilyForm(true, 'add');
        const newJobFamilyDesc = 'New Job Family Description';
        await user.type(jobFamilyDescInput, newJobFamilyDesc);
        expect(jobFamilyDescInput).toHaveValue(newJobFamilyDesc);
    });
});