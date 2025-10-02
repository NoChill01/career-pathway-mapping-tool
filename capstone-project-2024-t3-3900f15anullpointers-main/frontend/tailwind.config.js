/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        bgGray: 'var(--bg-gray)',
        bgGreen: 'var(--bg-green)',
        buttonGreen: 'var(--button-green)',
        buttonGreenHover: 'var(--button-green-hover)',
        buttonGreenActive: 'var(--button-green-active)',
        buttonRed: 'var(--button-red)',
        buttonRedHover: 'var(--button-red-hover)',
        buttonRedActive: 'var(--button-red-active)',
        textGray: 'var(--text-gray)',
        textColor: 'var(--text-color)',
        textHover: 'var(--text-hover)',
        hamGray: 'var(--ham-gray)',
        hamGrayHover: 'var(--ham-gray-hover)',
        hamGrayActive: 'var(--ham-gray-active)',
        borderColor: 'var(--border-color)',
        rangeColor: 'var(--range-color)',
      },
    },
  },
  plugins: [],
}

