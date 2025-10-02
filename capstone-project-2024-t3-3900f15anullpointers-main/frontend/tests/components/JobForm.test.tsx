import { render, screen, cleanup } from '@testing-library/react';
import JobForm from '../../src/components/forms/JobForm';
import Cookies from 'js-cookie';
import userEvent from '@testing-library/user-event';


describe('JobForm', () => {
    beforeEach(() => {
        vi.clearAllMocks();
    });

    afterEach(() => {
        cleanup();
    });

    vi.mock('js-cookie');

    const renderJobForm = async (editable: boolean, formType: string) => {
        const value = editable ? {'adminSessionToken': 'sometext' } : undefined;
        Cookies.get.mockReturnValue(value);
        render(<JobForm editable={editable} id={undefined} setEditable={() => { }} formType={formType} handleFunctionStates={{}} setRequired={() => { }} />);
        return {
            jobTitleInput: screen.getByLabelText(/Job Title/i),
            sectorSelect: screen.getByLabelText("Sectors:"),
            subsectorSelect: screen.getByLabelText(/Subsector/i),
            functionalAreaSelect: screen.getByLabelText(/Functional Area/i),
            jobFamilySelect: screen.getByLabelText(/Job Families/i),
            keywordsInput: screen.getByLabelText(/Keywords/i),
            jobTypeSelect: screen.getByLabelText(/Job Type/i),
            demandSelect: screen.getByLabelText(/Demand/i),
            jobDescInput: screen.getByLabelText(/Job Description/i),
            skillSelect: screen.getByLabelText(/Skills/i),
            techToolInput: screen.getByLabelText(/Tech Tools/i),
            jobRoleSelect: screen.getByLabelText("Potential Transition Roles(select):"),
            jobRoleInput: screen.getByLabelText("Potential Transition Roles(text):"),
            upskillingInput: screen.getByLabelText(/Upskilling/i),
        }
    };

    it('should render all fields as disabled when form is noneditable', async () => {
        const { jobTitleInput, sectorSelect, subsectorSelect, functionalAreaSelect, jobFamilySelect, keywordsInput, jobTypeSelect, demandSelect, jobDescInput, skillSelect, techToolInput, jobRoleSelect, jobRoleInput, upskillingInput } = await renderJobForm(false, 'view');
        expect(jobTitleInput).toBeDisabled();
        expect(sectorSelect).toBeDisabled();
        expect(subsectorSelect).toBeDisabled();
        expect(functionalAreaSelect).toBeDisabled();
        expect(jobFamilySelect).toBeDisabled();
        expect(keywordsInput).toBeDisabled();
        expect(jobTypeSelect).toBeDisabled();
        expect(demandSelect).toBeDisabled();
        expect(jobDescInput).toBeDisabled();
        expect(skillSelect).toBeDisabled();
        expect(techToolInput).toBeDisabled();
        expect(jobRoleSelect).toBeDisabled();
        expect(jobRoleInput).toBeDisabled();
        expect(upskillingInput).toBeDisabled();
    });

    it('should render all fields as enabled when form is editable', async () => {
        const { jobTitleInput, sectorSelect, subsectorSelect, functionalAreaSelect, jobFamilySelect, keywordsInput, jobTypeSelect, demandSelect, jobDescInput, skillSelect, techToolInput, jobRoleSelect, jobRoleInput, upskillingInput } = await renderJobForm(true, 'add');
        expect(jobTitleInput).toBeEnabled();
        expect(sectorSelect).toBeEnabled();
        expect(subsectorSelect).toBeEnabled();
        expect(functionalAreaSelect).toBeEnabled();
        expect(jobFamilySelect).toBeEnabled();
        expect(keywordsInput).toBeEnabled();
        expect(jobTypeSelect).toBeEnabled();
        expect(demandSelect).toBeEnabled();
        expect(jobDescInput).toBeEnabled();
        expect(skillSelect).toBeEnabled();
        expect(techToolInput).toBeEnabled();
        expect(jobRoleSelect).toBeEnabled();
        expect(jobRoleInput).toBeEnabled();
        expect(upskillingInput).toBeEnabled();
    });

    it('should allow the job title to be changed', async () => {
        const user = userEvent.setup();
        const { jobTitleInput } = await renderJobForm(true, 'add');
        const newJobTitle = 'New Job Title';
        await user.type(jobTitleInput, newJobTitle);
        expect(jobTitleInput).toHaveValue(newJobTitle);
    });
    
    it('should allow the job description to be changed', async () => {
        const user = userEvent.setup();
        const { jobDescInput } = await renderJobForm(true, 'add');
        const newJobDesc = 'New Job Description';
        await user.type(jobDescInput, newJobDesc);
        expect(jobDescInput).toHaveValue(newJobDesc);
    });

    it('should allow the keywords to be changed', async () => {
        const user = userEvent.setup();
        const { keywordsInput } = await renderJobForm(true, 'add');
        const newKeywords = 'New Keywords';
        await user.type(keywordsInput, newKeywords);
        expect(keywordsInput).toHaveValue(newKeywords);
    });

    it('should allow the tech tools to be changed', async () => {
        const user = userEvent.setup();
        const { techToolInput } = await renderJobForm(true, 'add');
        const newTechTools = 'New Tech Tools';
        await user.type(techToolInput, newTechTools);
        expect(techToolInput).toHaveValue(newTechTools);
    });

    it('should allow the upskilling to be changed', async () => {
        const user = userEvent.setup();
        const { upskillingInput } = await renderJobForm(true, 'add');
        const newUpskilling = 'New Upskilling';
        await user.type(upskillingInput, newUpskilling);
        expect(upskillingInput).toHaveValue(newUpskilling);
    });

    it('should allow the job role input to be changed', async () => {
        const user = userEvent.setup();
        const { jobRoleInput } = await renderJobForm(true, 'add');
        const newJobRole = 'New Job Role';
        await user.type(jobRoleInput, newJobRole);
        expect(jobRoleInput).toHaveValue(newJobRole);
    });

});