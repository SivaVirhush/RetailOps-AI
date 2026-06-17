/** @type {import('tailwindcss').Config} */
export default {
  content: ["./index.html", "./src/**/*.{ts,tsx}"],
  theme: {
    extend: {
      colors: {
        ink: "#17202a",
        panel: "#f7f8fa",
        line: "#dde2e8",
        teal: "#0f766e",
        amber: "#b45309"
      },
      boxShadow: {
        soft: "0 12px 32px rgba(23, 32, 42, 0.08)"
      }
    }
  },
  plugins: []
};
