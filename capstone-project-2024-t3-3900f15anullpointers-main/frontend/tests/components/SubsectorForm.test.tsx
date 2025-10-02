import { render, screen, cleanup, waitFor } from '@testing-library/react';
import SubsectorForm from '../../src/components/forms/SubsectorForm';
import Cookies from 'js-cookie';
import selectEvent from 'react-select-event';
import userEvent from '@testing-library/user-event';

describe('SubsectorForm', () => {
    beforeEach(() => { 
        vi.clearAllMocks();
    });

    afterEach(() => { 
        cleanup();
    });

    vi.mock('js-cookie');

    const renderSectorForm = async (editable: boolean, formType: string) => {
        Cookies.get.mockReturnValue(editable ? 'adminSessionToken' : undefined);
        render(<SubsectorForm editable={editable} id={undefined} setEditable={() => {}} formType={formType} handleFunctionStates={{}} setRequired={() => {}} />);
        return {
            subsectorNameInput: screen.getByLabelText(/Subsector Name/i),
            subsectorDescInput: screen.getByLabelText(/Subsector Description/i),
            sectorSelect: screen.getByLabelText(/Sectors/i),
            jobroleSelect: screen.getByLabelText(/Relevant Job Roles/i)
        }
    };

    it('should render all fields as disabled when form is noneditable', async () => {
        const { subsectorNameInput, subsectorDescInput, sectorSelect, jobroleSelect } = await renderSectorForm(false, 'view');
        expect(subsectorNameInput).toBeDisabled();
        expect(subsectorDescInput).toBeDisabled();
        expect(sectorSelect).toBeDisabled(); 
        expect(jobroleSelect).toBeDisabled();
    });

    it('should render all fields as enabled when form is editable', async () => {
        const { subsectorNameInput, subsectorDescInput, sectorSelect, jobroleSelect } = await renderSectorForm(true, 'add');
        expect(subsectorNameInput).toBeEnabled();
        expect(subsectorDescInput).toBeEnabled();
        expect(sectorSelect).toBeEnabled(); 
        expect(jobroleSelect).toBeEnabled();
    });

    it('should allow the subsector name to be changed', async () => {
        const user = userEvent.setup();
        const { subsectorNameInput } = await renderSectorForm(true, 'add');
        const newSectorName = 'New Sector Name';
        await user.type(subsectorNameInput, newSectorName);
        expect(subsectorNameInput).toHaveValue(newSectorName);
    });

    it('should allow the subsector description to be changed', async () => {
        const user = userEvent.setup();
        const { subsectorDescInput } = await renderSectorForm(true, 'add');
        const newSectorDesc = 'New Sector Description';
        await user.type(subsectorDescInput, newSectorDesc);

        expect(subsectorDescInput).toHaveValue(newSectorDesc);
    });

});