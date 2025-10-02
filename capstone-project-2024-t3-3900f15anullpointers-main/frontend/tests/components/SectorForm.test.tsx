import { render, screen, cleanup, waitFor } from '@testing-library/react';
import SectorForm from '../../src/components/forms/SectorForm';
import Cookies from 'js-cookie';
import selectEvent from 'react-select-event';
import userEvent from '@testing-library/user-event';

describe('SectorForm', () => {
    beforeEach(() => { 
        vi.clearAllMocks();
    });

    afterEach(() => { 
        cleanup();
    });

    vi.mock('js-cookie'); 

    const renderSectorForm = async (editable: boolean, formType: string) => {
        Cookies.get.mockReturnValue(editable ? 'adminSessionToken' : undefined);
        render(<SectorForm editable={editable} id={undefined} setEditable={() => {}} formType={formType} handleFunctionStates={{}} setRequired={() => {}} />);
        return {
            sectorNameInput: screen.getByLabelText(/Sector Name/i),
            sectorDescInput: screen.getByLabelText(/Sector Description/i),
            subsectorSelect: screen.getByLabelText(/Subsectors/i),
            jobroleSelect: screen.getByLabelText(/Relevant Job Roles/i)
        }
    };

    it('should render all fields as disabled when form is noneditable', async () => {
        const { sectorNameInput, sectorDescInput, subsectorSelect, jobroleSelect } = await renderSectorForm(false, 'view');
        expect(sectorNameInput).toBeDisabled();
        expect(sectorDescInput).toBeDisabled();
        expect(subsectorSelect).toBeDisabled(); 
        expect(jobroleSelect).toBeDisabled();
    });

    it('should render all fields as enabled when form is editable', async () => {
        const { sectorNameInput, sectorDescInput, subsectorSelect, jobroleSelect } = await renderSectorForm(true, 'add');
        expect(sectorNameInput).toBeEnabled();
        expect(sectorDescInput).toBeEnabled();
        expect(subsectorSelect).toBeEnabled(); 
        expect(jobroleSelect).toBeEnabled();
    });

    it('should allow the sector name to be changed', async () => {
        const user = userEvent.setup();
        const { sectorNameInput } = await renderSectorForm(true, 'add');
        const newSectorName = 'New Sector Name';
        await user.type(sectorNameInput, newSectorName);
        expect(sectorNameInput).toHaveValue(newSectorName);
    });

    it('should allow the sector description to be changed', async () => {
        const user = userEvent.setup();
        const { sectorDescInput } = await renderSectorForm(true, 'add');
        const newSectorDesc = 'New Sector Description';
        await user.type(sectorDescInput, newSectorDesc);
        expect(sectorDescInput).toHaveValue(newSectorDesc);
    });

});
