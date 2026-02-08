// next.config.js
/** @type {import('next').NextConfig} */
const nextConfig = {
  env: {
    // Environment variables that should be exposed to the client
    NEXT_PUBLIC_APP_URL: process.env.NEXT_PUBLIC_APP_URL,
    NEXT_PUBLIC_API_BASE_URL: process.env.NEXT_PUBLIC_API_BASE_URL,
  },
}

module.exports = nextConfig