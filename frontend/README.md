# Evolution of Todo - Phase II Frontend

This is the Next.js frontend for Phase II of the Evolution of Todo project.

## Quick Start

### 1. Install Dependencies

```bash
cd frontend
npm install
```

### 2. Configure Environment

Copy `.env.example` to `.env.local`:

```bash
cp .env.example .env.local
# Edit .env.local if needed
```

### 3. Run the Development Server

```bash
npm run dev
```

The application will be available at `http://localhost:3000`

## Pages

- `/` - Redirects to /todos or /signin based on auth state
- `/signin` - Sign in page
- `/signup` - Sign up page
- `/todos` - Todo list (requires authentication)

## Project Structure

```
frontend/
├── src/
│   ├── app/                    # Next.js App Router
│   │   ├── (auth)/             # Auth route group (unauthenticated)
│   │   │   ├── signin/
│   │   │   └── signup/
│   │   ├── (dashboard)/        # Protected route group
│   │   │   └── todos/
│   │   ├── layout.tsx
│   │   ├── page.tsx
│   │   └── globals.css
│   ├── components/
│   │   ├── todos/
│   │   │   ├── AddTodo.tsx
│   │   │   └── TodoList.tsx
│   │   └── ui/
│   ├── lib/
│   │   ├── api.ts              # API client
│   │   └── auth.ts             # Auth context
│   └── types/
│       └── api.ts              # TypeScript types
├── tests/
│   ├── unit/
│   └── e2e/
├── package.json
├── tsconfig.json
├── next.config.js
└── .env.example
```

## Features

- User registration and sign-in
- JWT-based authentication
- Create, read, update, delete todos
- Toggle todo completion
- Responsive design
- Error handling with user-friendly messages
