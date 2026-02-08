import { NextRequest, NextResponse } from 'next/server';

// Protected routes that require authentication
const protectedRoutes = ['/dashboard', '/dashboard/tasks'];

export function middleware(request: NextRequest) {
  // Check if the requested path is a protected route
  const isProtectedRoute = protectedRoutes.some(route =>
    request.nextUrl.pathname.startsWith(route)
  );

  if (isProtectedRoute) {
    // Check if JWT token exists in cookies or localStorage
    // In Next.js middleware, we can only access cookies, not localStorage
    const token = request.cookies.get('jwt_token')?.value ||
                  request.headers.get('authorization')?.replace('Bearer ', '');

    // If no token is found, redirect to sign-in page
    if (!token) {
      // Store the attempted destination URL to redirect after sign-in
      const requestedUrl = request.url;
      const redirectUrl = new URL('/sign-in', request.url);
      redirectUrl.searchParams.set('callbackUrl', requestedUrl);

      return NextResponse.redirect(redirectUrl);
    }

    // If token exists, verify it by making a request to the backend
    // For now, we'll just check if it exists, but in a real app you'd verify the JWT
    try {
      // In a real implementation, you would decode and verify the JWT here
      // For this example, we'll just check if it exists and has the right format
      if (token && token.length > 10) {
        // Token appears valid, allow access to protected route
        return NextResponse.next();
      } else {
        // Token is invalid, redirect to sign-in
        const redirectUrl = new URL('/sign-in', request.url);
        return NextResponse.redirect(redirectUrl);
      }
    } catch (error) {
      // Token verification failed, redirect to sign-in
      const redirectUrl = new URL('/sign-in', request.url);
      return NextResponse.redirect(redirectUrl);
    }
  }

  // For non-protected routes, allow access
  return NextResponse.next();
}

// Specify which paths the middleware should run on
export const config = {
  matcher: [
    /*
     * Match all request paths except for the ones starting with:
     * - api (API routes)
     * - _next/static (static files)
     * - _next/image (image optimization files)
     * - favicon.ico (favicon file)
     */
    '/((?!api|_next/static|_next/image|favicon.ico).*)',
  ],
};