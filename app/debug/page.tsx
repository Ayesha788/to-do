'use client';

import { useState, useEffect } from 'react';

export default function DebugPage() {
  const [envVars, setEnvVars] = useState<any>(null);
  const [baseUrl, setBaseUrl] = useState<string>('');

  useEffect(() => {
    // Check the environment variable
    const apiUrl = process.env.NEXT_PUBLIC_API_BASE_URL;
    console.log('NEXT_PUBLIC_API_BASE_URL:', apiUrl);

    // Import dynamically to check the actual API client configuration
    import('../../lib/api').then((module) => {
      // We can't directly access the axios instance, but we can log what we know
      console.log('Expected base URL:', apiUrl || 'http://localhost:8000');
      setBaseUrl(apiUrl || 'http://localhost:8000');
    });

    // Create a simple object with public env vars
    const publicEnvVars: any = {};
    Object.keys(process.env).forEach(key => {
      if (key.startsWith('NEXT_PUBLIC_')) {
        publicEnvVars[key] = process.env[key as keyof typeof process.env];
      }
    });

    setEnvVars(publicEnvVars);
  }, []);

  return (
    <div className="p-4">
      <h1>Debug Environment Variables</h1>

      <div>
        <h2>Public Environment Variables:</h2>
        <pre>{JSON.stringify(envVars, null, 2)}</pre>

        <h2>Detected API Base URL:</h2>
        <p>{baseUrl}</p>

        <h2>Current window location:</h2>
        <p>{typeof window !== 'undefined' ? window.location.href : 'Server'}</p>

        <br />
        <a href="/">Go back to home</a>
      </div>
    </div>
  );
}