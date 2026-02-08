// Test script to verify environment variables
require('dotenv').config();

console.log('NEXT_PUBLIC_API_BASE_URL:', process.env.NEXT_PUBLIC_API_BASE_URL);
console.log('BACKEND_API_URL:', process.env.BACKEND_API_URL);
console.log('All env vars containing "API":');
Object.keys(process.env).filter(key => key.includes('API')).forEach(key => {
  console.log(`${key}: ${process.env[key]}`);
});