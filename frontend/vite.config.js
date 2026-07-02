import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    host: true, // Listen on all network interfaces for container access
    watch: {
      usePolling: true, // Enable polling for reliable hot reloading in Docker volumes
    },
  },
})
