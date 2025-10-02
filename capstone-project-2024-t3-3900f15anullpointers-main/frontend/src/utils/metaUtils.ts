import Cookies from 'js-cookie';

// based on the cookie value, this will update the dark mode setting
export const updateDarkModebyCookie = (
    setIsDarkMode: React.Dispatch<React.SetStateAction<boolean>>) => {
    const cookieColorScheme = Cookies.get('color-scheme');
    if (cookieColorScheme === undefined) {
        Cookies.set('color-scheme', 'light');
        setIsDarkMode(false);
    } else if (cookieColorScheme === 'dark') {
        setIsDarkMode(true);
    } else {
        setIsDarkMode(false);
    }
};

// adjust colour scheme based on dark/light mode
export const setPreferredColorScheme = (isDarkMode: boolean) => {
    if (isDarkMode) {
      document.documentElement.classList.add("dark");
    } else {
      document.documentElement.classList.remove("dark");
    }
};

export const toggleDarkMode = (
    isDarkMode: boolean,
    setIsDarkMode: React.Dispatch<React.SetStateAction<boolean>>) => {
    const newMode = !isDarkMode;
    setIsDarkMode(newMode);
    Cookies.set('color-scheme', newMode ? 'dark' : 'light');
    setPreferredColorScheme(newMode);
};