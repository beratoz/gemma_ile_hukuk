/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      colors: {
        zemin: '#F4F6F4',
        kagit: '#FFFFFF',
        murekkep: '#17211D',
        soluk: '#56625C',
        cizgi: '#D7DDD9',
        yesil: { DEFAULT: '#1F4D3F', koyu: '#163A2F', acik: '#E6EEEA' },
        hata: { DEFAULT: '#A32A2A', acik: '#FBECEB' },
        uyari: { DEFAULT: '#7A4D00', acik: '#FBF2DF' },
      },
      fontFamily: {
        sans: ['"Source Sans 3 Variable"', 'system-ui', 'sans-serif'],
        serif: ['"Source Serif 4 Variable"', 'Georgia', 'serif'],
      },
    },
  },
  plugins: [],
}
