import { render, screen, cleanup } from '@testing-library/react';
import JobDemandForm from '../../src/components/forms/JobDemandForm';
import user from '@testing-library/user-event';
import Cookies from 'js-cookie';

describe('JobDemandForm', () => {
    beforeEach(() => {
        vi.clearAllMocks();
    });
    
    afterEach(() => {
        cleanup();
    });

    vi.mock('js-cookie');

    const renderJobDemand = async (editable: boolean, formType: string) => {
        Cookies.get.mockReturnValue(editable ? 'adminSessionToken' : undefined);
        render(<JobDemandForm editable={editable} id={undefined} setEditable={() => { }} formType={formType} handleFunctionStates={{}} setRequired={() => { }} />);
        return {
            jobDemandDescInput: screen.getByLabelText(/Job Demand Description/i),
        }
    };

    it('should allow the job demand description to be changed', async () => {
        user.setup();
        const { jobDemandDescInput } = await renderJobDemand(true, 'add');
        const newJobDemandDesc = 'New Job Demand Description';
        await user.type(jobDemandDescInput, newJobDemandDesc);
        expect(jobDemandDescInput).toHaveValue(newJobDemandDesc);
    });





})