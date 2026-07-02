/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,jsx,ts,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // We will define specific HSL brand colors in Phase 5 to wow users with rich aesthetics,
        // and keep base tailwind color configurations simple for now.
      }
    },
  },
  plugins: [],
}
