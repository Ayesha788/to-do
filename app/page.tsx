import Link from 'next/link';

export default function HomePage() {
  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 flex flex-col items-center justify-center p-4">
      <div className="max-w-md w-full space-y-8">
        <div className="text-center">
          <h1 className="text-4xl font-bold text-gray-900 mb-4">Welcome to Todo App</h1>
          <p className="text-lg text-gray-600 mb-8">
            A secure, user-scoped task management application with persistent storage
          </p>
        </div>

        <div className="flex flex-col sm:flex-row gap-4 justify-center">
          <Link
            href="/sign-up"
            className="btn btn-primary px-6 py-3 text-white font-medium rounded-md hover:bg-blue-700 transition-colors text-center"
          >
            Get Started
          </Link>

          <Link
            href="/sign-in"
            className="btn btn-secondary px-6 py-3 font-medium rounded-md bg-gray-200 text-gray-800 hover:bg-gray-300 transition-colors text-center"
          >
            Sign In
          </Link>
        </div>

        <div className="mt-8 text-center text-sm text-gray-500">
          <p>Manage your tasks securely with our easy-to-use interface</p>
        </div>
      </div>
    </div>
  );
}