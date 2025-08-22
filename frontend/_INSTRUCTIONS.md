# Frontend Development Instructions

## 🎯 Overview
This is the Next.js 14 + TypeScript frontend for SkyMail AI. Follow these guidelines when adding or modifying frontend code.

## 📁 Folder Structure & Responsibilities

### `/src/app/` - Next.js App Router
- **Purpose**: Page components and routing using Next.js 13+ app directory
- **Rules**: 
  - Use server components by default
  - Client components only when needed (use "use client" directive)
  - Follow Next.js 13+ conventions for layouts and pages

### `/src/components/` - Reusable Components
- **ui/**: Base UI components (buttons, inputs, modals, etc.)
  - Keep components generic and reusable
  - Use Tailwind CSS for styling
  - Include proper TypeScript interfaces
- **forms/**: Form components and validation
  - Use react-hook-form for form handling
  - Include validation schemas
- **layout/**: Layout components (header, sidebar, navigation)
  - Responsive design required
  - Dark/light mode support
- **dashboard/**: Dashboard-specific components
  - Campaign management UI
  - Analytics visualization
- **campaigns/**: Campaign-related components
  - Campaign builder
  - Email editor
  - Campaign list/table
- **analytics/**: Analytics and reporting components
  - Charts and graphs
  - Data visualization
- **ai/**: AI-powered components
  - Content generation UI
  - AI suggestions
  - Optimization tools
- **providers/**: Context providers
  - Authentication context
  - Theme context
  - Global state management

### `/src/hooks/` - Custom React Hooks
- **Purpose**: Reusable logic and state management
- **Rules**:
  - Use "use" prefix for hook names
  - Include proper TypeScript types
  - Handle loading and error states
  - Follow React hooks best practices

### `/src/lib/` - Utility Libraries
- **Purpose**: Third-party library configurations and utilities
- **Examples**: API client setup, authentication helpers, etc.

### `/src/types/` - TypeScript Definitions
- **Purpose**: Type definitions and interfaces
- **Rules**:
  - Use PascalCase for type names
  - Include proper JSDoc comments
  - Export types from index.ts files

### `/src/store/` - State Management
- **Purpose**: Zustand stores for global state
- **Rules**:
  - Keep stores focused and small
  - Use TypeScript for type safety
  - Include proper error handling

### `/src/api/` - API Client
- **Purpose**: API service functions and client setup
- **Rules**:
  - Use axios for HTTP requests
  - Include proper error handling
  - Use TypeScript for request/response types

### `/src/utils/` - Utility Functions
- **Purpose**: Helper functions and utilities
- **Rules**:
  - Keep functions pure when possible
  - Include proper TypeScript types
  - Add unit tests for complex utilities

## 🎨 Styling Guidelines

### Tailwind CSS
- Use Tailwind utility classes for styling
- Follow the design system defined in `tailwind.config.js`
- Use custom CSS only when necessary
- Maintain responsive design principles

### Component Styling
- Use the predefined component classes from `globals.css`
- Follow the color scheme and spacing system
- Ensure accessibility compliance (WCAG 2.1 AA)

## 🔧 Development Rules

### TypeScript
- Use strict TypeScript configuration
- Define proper interfaces for all props and data
- Avoid `any` type - use proper typing
- Use generics when appropriate

### React Best Practices
- Use functional components with hooks
- Implement proper error boundaries
- Use React.memo for performance optimization when needed
- Follow the rules of hooks

### State Management
- Use local state for component-specific data
- Use Zustand for global state
- Use React Query for server state
- Implement proper loading and error states

### Performance
- Implement code splitting where appropriate
- Use Next.js Image component for images
- Optimize bundle size
- Implement proper caching strategies

## 🧪 Testing Guidelines

### Unit Tests
- Test all utility functions
- Test custom hooks
- Test component logic (not styling)
- Use Jest and React Testing Library

### Integration Tests
- Test component interactions
- Test form submissions
- Test API integrations
- Use Playwright for E2E tests

## 🔒 Security Considerations

### Authentication
- Implement proper JWT token handling
- Secure token storage
- Implement token refresh logic
- Handle authentication errors gracefully

### Data Validation
- Validate all user inputs
- Sanitize data before sending to API
- Implement proper error handling
- Use TypeScript for type safety

## 📱 Responsive Design

### Mobile-First Approach
- Design for mobile devices first
- Use responsive breakpoints consistently
- Test on various screen sizes
- Ensure touch-friendly interactions

### Accessibility
- Follow WCAG 2.1 AA guidelines
- Use semantic HTML elements
- Implement proper ARIA labels
- Ensure keyboard navigation

## 🚀 Deployment

### Build Optimization
- Optimize images and assets
- Implement proper caching
- Use Next.js optimization features
- Monitor bundle size

### Environment Variables
- Use `.env.local` for local development
- Never commit sensitive data
- Use proper environment variable validation
- Document all required environment variables

## 📋 TODO Markers

When adding new features, use these TODO markers:

```typescript
// TODO: Implement AI content generation feature
// TODO: Add real-time campaign updates via WebSocket
// TODO: Implement drag-and-drop email builder
// TODO: Add advanced analytics dashboard
// TODO: Implement A/B testing functionality
// TODO: Add email template library
// TODO: Implement subscriber segmentation UI
// TODO: Add campaign scheduling interface
// TODO: Implement email preview functionality
// TODO: Add export/import functionality
```

## 🔄 AI Collaboration Guidelines

When working with AI assistants:
1. Provide clear, specific requirements
2. Include relevant context and existing code
3. Specify the exact file and location for changes
4. Request TypeScript types and interfaces
5. Ask for proper error handling
6. Ensure responsive design implementation
7. Request accessibility considerations
8. Ask for performance optimizations

## 📚 Resources

- [Next.js Documentation](https://nextjs.org/docs)
- [React Documentation](https://react.dev)
- [TypeScript Handbook](https://www.typescriptlang.org/docs)
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [Zustand Documentation](https://github.com/pmndrs/zustand)
- [React Query Documentation](https://tanstack.com/query/latest)
