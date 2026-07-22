/** @type {import('tailwindcss').Config} */

export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}"
  ],

  theme: {
    extend: {

      colors: {

        background: "#F4F6F8",

        surface: "#FFFFFF",

        sidebar: "#1E293B",

        primary: "#2563EB",

        secondary: "#475569",

        success: "#16A34A",

        warning: "#D97706",

        danger: "#DC2626",

        info: "#0891B2",

        border: "#CBD5E1",

        text: {

          primary: "#0F172A",

          secondary: "#475569",

          muted: "#94A3B8"
        }
      },

      fontFamily: {

        sans: [
          "Inter",
          "sans-serif"
        ]
      },

      borderRadius: {

        lg: "12px",

        xl: "16px"
      },

      boxShadow: {

        card: "0 2px 8px rgba(15,23,42,0.08)",

        sidebar: "2px 0 8px rgba(15,23,42,0.08)",

        dropdown: "0 8px 24px rgba(15,23,42,0.12)"
      },

      spacing: {

        18: "4.5rem",

        22: "5.5rem",

        26: "6.5rem"
      },

      transitionDuration: {

        250: "250ms"
      }
    }
  },

  plugins: []
}