/** @type {import('tailwindcss').Config} */
module.exports = {
  darkMode: 'class',
  content: [
    "./index.html",
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: {
          50: '#f0f9ff',
          100: '#e0f2fe',
          200: '#bae6fd',
          300: '#7dd3fc',
          400: '#38bdf8',
          500: '#0ea5e9',
          600: '#0284c7',
          700: '#0369a1',
          800: '#075985',
          900: '#0c4a6e',
        },
        surface: {
          0: '#ffffff',
          50: '#fafafa',
          100: '#f5f5f5',
          900: '#0b1220',
          800: '#0f172a',
          700: '#111827',
          600: '#1f2937',
          500: '#374151'
        },
      },
      boxShadow: {
        elevation1: '0 1px 2px rgba(0,0,0,0.12), 0 1px 3px rgba(0,0,0,0.08)',
        elevation2: '0 2px 4px rgba(0,0,0,0.14), 0 3px 6px rgba(0,0,0,0.10)',
        elevation3: '0 4px 8px rgba(0,0,0,0.16), 0 6px 12px rgba(0,0,0,0.10)',
      },
      borderRadius: {
        'md2': '12px',
        'lg2': '16px'
      }
    },
  },
  plugins: [],
}

