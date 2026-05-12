/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#f0fdf4',
          100: '#dcfce7',
          200: '#bbf7d0',
          300: '#86efac',
          400: '#4ade80',
          500: '#22c55e',
          600: '#16a34a',
          700: '#15803d',
          800: '#166534',
          900: '#14532d',
          950: '#052e16',
        },
        earth: {
          50: '#fdf8f0',
          100: '#f5e6d0',
          200: '#ebd0a8',
          300: '#d4a86a',
          400: '#c48d42',
          500: '#a67332',
          600: '#8b5e2a',
          700: '#704b24',
          800: '#5a3d20',
          900: '#4a331c',
          950: '#2d1f10',
        },
        agro: {
          50: '#f0f9f0',
          100: '#d9f0d9',
          200: '#b3e0b3',
          300: '#7dc87d',
          400: '#4caf4c',
          500: '#2e8b2e',
          600: '#236b23',
          700: '#1c551c',
          800: '#184418',
          900: '#143714',
          950: '#0a1f0a',
        }
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', '-apple-system', 'sans-serif'],
      },
      boxShadow: {
        'agro': '0 4px 6px -1px rgba(34, 197, 94, 0.1), 0 2px 4px -2px rgba(34, 197, 94, 0.1)',
        'card': '0 1px 3px 0 rgba(0, 0, 0, 0.1), 0 1px 2px -1px rgba(0, 0, 0, 0.1)',
        'card-hover': '0 10px 15px -3px rgba(0, 0, 0, 0.1), 0 4px 6px -4px rgba(0, 0, 0, 0.1)',
      }
    },
  },
  plugins: [],
}
