/** Brand colors: deep navy and cobalt (church-window blues) with gold accents. */
module.exports = {
  content: ['./src/pages/**/*.html', './tools/**/*.py', './src/js/**/*.js'],
  theme: {
    extend: {
      colors: {
        navy:      { 700: '#1F4E8C', 900: '#0F2A4A' },
        cobalt:    { 500: '#2F6DB5' },
        ice:       { 300: '#B9D3EE' },
        amber:     { 500: '#D4A24C' },
        marigold:  { 400: '#E8B85C' },
        lead:      { 900: '#18212E' },
        parchment: { 50:  '#FBF5EA' },
        brass:     { 600: '#8C6A2F' },
      },
      fontFamily: {
        display: ['Cinzel', 'Georgia', 'serif'],
        body:    ['Inter', 'system-ui', 'sans-serif'],
        script:  ['"Cormorant Garamond"', 'Georgia', 'serif'],
      },
      maxWidth: { prose: '68ch' },
    },
  },
  plugins: [],
};
