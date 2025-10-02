import { render, screen } from '@testing-library/react'
import FunctionalAreaForm from '../../src/components/forms/FunctionalAreaForm'
import Cookies from 'js-cookie'
import user from '@testing-library/user-event'

describe('FunctionalAreaForm', () => {
    vi.mock('js-cookie')

    const renderFunctionalAreaForm = async (editable: boolean, formType: string) => {
        Cookies.get.mockReturnValue(editable ? 'adminSessionToken' : undefined)
        render(<FunctionalAreaForm editable={editable} id={undefined} setEditable={() => { }} formType={formType} handleFunctionStates={{}} setRequired={() => { }} />)
        return {
            functionalAreaTitleInput: screen.getByLabelText(/Functional Area Name/i),
            functionalAreaDescriptionInput: screen.getByLabelText(/Functional Area Description/i),
            jobFamilySelect: screen.getByLabelText(/Job Families/i),
            jobRoleSelect: screen.getByLabelText(/Job Roles/i),
        }
    }

    it('should allow the functional area title to be changed', async () => {
        user.setup()
        const { functionalAreaTitleInput } = await renderFunctionalAreaForm(true, 'add')
        const newFunctionalAreaTitle = 'New Functional Area Title'
        await user.type(functionalAreaTitleInput, newFunctionalAreaTitle)
        expect(functionalAreaTitleInput).toHaveValue(newFunctionalAreaTitle)
    })

    it('should allow the functional area description to be changed', async () => {
        user.setup();
        const { functionalAreaDescriptionInput } = await renderFunctionalAreaForm(true, 'add')
        const newFunctionalAreaDescription = 'New Functional Area Description'
        await user.type(functionalAreaDescriptionInput, newFunctionalAreaDescription)
        expect(functionalAreaDescriptionInput).toHaveValue(newFunctionalAreaDescription)
    })
});