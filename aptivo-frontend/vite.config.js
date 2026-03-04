import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'

export default defineConfig({
    plugins: [react()],
    server: {
        port: 3000,
        proxy: {
            '/api': {
                target: 'http://localhost:8000',
                changeOrigin: true,
                secure: false,
                timeout: 1200000, // 20 minutes
                proxyTimeout: 1200000, // 20 minutes
                rewrite: (path) => path.replace(/^\/api/, '')
            }
        }
    }
})
