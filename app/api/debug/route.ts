import { NextResponse } from 'next/server';

export async function GET() {
  // Return environment variables
  const envVars = {
    NEXT_PUBLIC_API_BASE_URL: process.env.NEXT_PUBLIC_API_BASE_URL,
    BACKEND_API_URL: process.env.BACKEND_API_URL,
    NODE_ENV: process.env.NODE_ENV
  };

  return NextResponse.json(envVars);
}