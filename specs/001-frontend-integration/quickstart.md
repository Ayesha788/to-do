# Quickstart Guide: Frontend UI & Full Integration

## Prerequisites
- Node.js 18+ installed
- Access to the backend API (FastAPI server running)
- Better Auth configured with JWT tokens

## Project Setup

### 1. Initialize Next.js Project
```bash
npx create-next-app@latest frontend --typescript --tailwind --eslint --app --src-dir --import-alias "@/*"
cd frontend
```

### 2. Install Dependencies
```bash
npm install @better-auth/react @better-auth/client better-auth
npm install axios
```

### 3. Environment Configuration
Create `.env.local` file:
```env
NEXT_PUBLIC_API_BASE_URL=http://localhost:8000
NEXT_PUBLIC_BETTER_AUTH_URL=http://localhost:3000
BETTER_AUTH_SECRET=your-secret-key
```

## Core Implementation Steps

### 1. Authentication Setup
1. Configure Better Auth in `app/providers/auth-provider.tsx`
2. Implement sign-in/sign-up pages in `app/(auth)/`
3. Create authentication hooks in `hooks/use-auth.ts`

### 2. API Client Implementation
1. Create API client in `lib/api.ts` with JWT token handling
2. Implement request/response interceptors
3. Add error handling and retry logic

### 3. Task Management Components
1. Build task list component in `components/tasks/task-list.tsx`
2. Create task form component in `components/tasks/task-form.tsx`
3. Implement task item component in `components/tasks/task-item.tsx`

### 4. Route Protection
1. Implement middleware in `middleware.ts` for route protection
2. Create protected layout in `app/dashboard/layout.tsx`
3. Add authentication guards to sensitive routes

## Running the Application

### Development
```bash
npm run dev
```

Application will be available at `http://localhost:3000`

### Production Build
```bash
npm run build
npm run start
```

## Key Integration Points

### API Communication
- All authenticated requests must include `Authorization: Bearer {token}` header
- Use the centralized API client from `lib/api.ts`
- Handle 401 responses by redirecting to sign-in page

### State Management
- Authentication state managed via Context API
- Task state managed locally in components with API synchronization
- Loading and error states handled consistently across components

### Responsive Design
- Use Tailwind CSS utility classes for responsive layouts
- Implement mobile-first design approach
- Test across device sizes (320px to 1920px width)

## Testing

### Unit Tests
```bash
npm run test
```

### Integration Tests
```bash
npm run test:integration
```

## Deployment

### Environment Variables Required
- `NEXT_PUBLIC_API_BASE_URL` - Backend API URL
- `NEXT_PUBLIC_BETTER_AUTH_URL` - Better Auth URL
- `NODE_ENV` - Set to 'production' for production builds