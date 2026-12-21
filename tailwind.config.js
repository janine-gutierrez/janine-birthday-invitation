/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ["./index.html", "./script.js"],
  theme: {
    extend: {
      colors: {
        cream: "#F9F6F0",
        champagne: "#EFE9DF",
        blush: "#EAD8D7",
        ink: "#1E1B18",
        gold: "#B8860B",
        rose: "#C08497",
        sage: "#A9B4A2",
      },
      fontFamily: {
        display: ['"Cormorant Garamond"', "Didot", '"Bodoni 72"', "Baskerville", "serif"],
        sans: ['"Plus Jakarta Sans"', '"Avenir Next"', "Avenir", "Helvetica", "sans-serif"],
        mono: ['"Space Mono"', "Menlo", "monospace"],
        script: ['"Snell Roundhand"', '"Cormorant Garamond"', "serif"],
      },
    },
  },
  plugins: [],
};
