/* eslint-disable testing-library/no-node-access */
import { render, screen } from '@testing-library/react';
import userEvent from '@testing-library/user-event';
import LightDarkModeButton from '../../src/components/LightDarkModeButton';

describe('LightDarkModeButton', () => {
  it('should render the LightDarkModeButton', () => {
    render(<LightDarkModeButton isDarkMode={false} onChange={() => {}} />);
    const lightDarkModeButton = screen.getByTestId('light-dark-mode-button');
    expect(lightDarkModeButton).toBeInTheDocument();
  });

  it('should call the toggleDarkMode function when the LightDarkModeButton is clicked', async () => {
    const mockToggleDarkMode = vi.fn();
    render(<LightDarkModeButton isDarkMode={false} onChange={mockToggleDarkMode} />);
    const lightDarkModeButton = screen.getByTestId('light-dark-mode-button');
    const darkModeSwitch = lightDarkModeButton.querySelector('svg'); 
    if (darkModeSwitch) {
      await userEvent.click(darkModeSwitch);
    }
    expect(mockToggleDarkMode).toHaveBeenCalled();
  });
});