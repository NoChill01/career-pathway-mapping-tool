import { render, screen } from '@testing-library/react'
import HomeButton from "../../src/components/HomeButton"
import { handleHomeRoute } from "../../src/routes"
import userEvent from '@testing-library/user-event'

vi.mock("../../src/routes", () => ({
    handleHomeRoute: vi.fn()
}))

describe('group', () => {
    it('should render the home button with an image with a heading', () => {
        render(<HomeButton />)

        const image = screen.getByRole('img');
        expect(image).toBeInTheDocument();

        const heading = screen.getByRole('heading');
        expect(heading).toBeInTheDocument();

    });

    it('should call the handleHomeRoute function when it being clicked', async () => {
        const user = userEvent.setup();
        render(<HomeButton />)
        const heading = screen.getByRole('heading');
        await user.click(heading);
        expect(handleHomeRoute).toHaveBeenCalled();
    })
})