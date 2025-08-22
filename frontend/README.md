# SkyMail AI Frontend

Next.js 14 + TypeScript frontend for the SkyMail AI intelligent email marketing automation platform.

## 🚀 Quick Start

### Prerequisites

- Node.js 18+ 
- npm or yarn
- Backend API running (see backend README)

### Installation

1. **Clone the repository**
   ```bash
   git clone <repository-url>
   cd ai-intelligent-email-marketing-automation/frontend
   ```

2. **Install dependencies**
   ```bash
   npm install
   # or
   yarn install
   ```

3. **Set up environment variables**
   ```bash
   cp env.example .env.local
   # Edit .env.local with your configuration
   ```

4. **Start development server**
   ```bash
   npm run dev
   # or
   yarn dev
   ```

5. **Open your browser**
   Navigate to [http://localhost:3000](http://localhost:3000)

## 📁 Project Structure

```
frontend/
├── src/
│   ├── app/                  # Next.js 13+ app directory
│   │   ├── (auth)/           # Authentication routes
│   │   ├── (dashboard)/      # Protected dashboard routes
│   │   ├── globals.css       # Global styles
│   │   ├── layout.tsx        # Root layout
│   │   └── page.tsx          # Landing page
│   ├── components/           # Reusable React components
│   │   ├── ui/               # Base UI components
│   │   ├── forms/            # Form components
│   │   ├── layout/           # Layout components
│   │   ├── dashboard/        # Dashboard components
│   │   ├── campaigns/        # Campaign components
│   │   ├── analytics/        # Analytics components
│   │   ├── ai/               # AI-powered components
│   │   └── providers/        # Context providers
│   ├── hooks/                # Custom React hooks
│   ├── lib/                  # Utility libraries
│   ├── types/                # TypeScript definitions
│   ├── store/                # Zustand stores
│   ├── api/                  # API client
│   ├── utils/                # Utility functions
│   └── styles/               # Additional styles
├── public/                   # Static assets
├── package.json              # Dependencies
├── next.config.js            # Next.js config
├── tailwind.config.js        # Tailwind CSS config
├── tsconfig.json             # TypeScript config
└── env.example               # Environment template
```

## 🛠️ Available Scripts

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run start` - Start production server
- `npm run lint` - Run ESLint
- `npm run type-check` - Run TypeScript type checking
- `npm run test` - Run tests
- `npm run test:watch` - Run tests in watch mode
- `npm run test:coverage` - Run tests with coverage

## 🎨 Styling

This project uses **Tailwind CSS** for styling with a custom design system:

- **Colors**: Primary (blue), Secondary (cyan), Success (green), Warning (yellow), Error (red)
- **Typography**: Inter font family
- **Components**: Pre-built component classes in `globals.css`
- **Dark Mode**: Supported with `dark:` prefix classes

### Custom CSS Classes

```css
/* Buttons */
.btn-primary, .btn-secondary, .btn-outline, .btn-ghost

/* Cards */
.card, .card-header, .card-body, .card-footer

/* Forms */
.form-input, .form-label, .form-error

/* Badges */
.badge-success, .badge-warning, .badge-error, .badge-info

/* Utilities */
.text-gradient, .glass, .animate-fade-in, .animate-slide-up
```

## 🔧 Configuration

### Environment Variables

Create a `.env.local` file with the following variables:

```env
# API Configuration
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000

# Authentication
NEXT_PUBLIC_AUTH_DOMAIN=your-auth-domain
NEXT_PUBLIC_AUTH_CLIENT_ID=your-auth-client-id

# Analytics (Optional)
NEXT_PUBLIC_GA_TRACKING_ID=your-ga-tracking-id
NEXT_PUBLIC_SENTRY_DSN=your-sentry-dsn

# Feature Flags
NEXT_PUBLIC_ENABLE_AI_FEATURES=true
NEXT_PUBLIC_ENABLE_REAL_TIME_UPDATES=true
NEXT_PUBLIC_ENABLE_ANALYTICS=true
```

### Next.js Configuration

The project uses Next.js 14 with the following features:

- **App Router**: Next.js 13+ app directory structure
- **TypeScript**: Strict type checking enabled
- **SWC**: Fast compilation and minification
- **Image Optimization**: Automatic image optimization
- **Font Optimization**: Google Fonts optimization

## 📱 Features

### Core Features
- **Campaign Management**: Create, edit, and manage email campaigns
- **AI-Powered Content**: Generate content using GPT-4 and Claude
- **Real-time Analytics**: Live campaign performance tracking
- **Subscriber Management**: Manage email lists and segments
- **Email Builder**: Drag-and-drop email editor
- **A/B Testing**: Test different campaign variations

### Technical Features
- **Responsive Design**: Mobile-first approach
- **Dark Mode**: Toggle between light and dark themes
- **Real-time Updates**: WebSocket integration for live updates
- **Offline Support**: Service worker for offline functionality
- **Performance**: Optimized for fast loading and smooth interactions

## 🔒 Security

- **JWT Authentication**: Secure token-based authentication
- **Input Validation**: Client-side validation with proper error handling
- **XSS Protection**: Content sanitization and secure rendering
- **HTTPS**: Enforced in production environments

## 🧪 Testing

### Running Tests

```bash
# Run all tests
npm run test

# Run tests in watch mode
npm run test:watch

# Run tests with coverage
npm run test:coverage
```

### Test Structure

- **Unit Tests**: Test individual components and utilities
- **Integration Tests**: Test component interactions
- **E2E Tests**: Test complete user workflows

## 🚀 Deployment

### Vercel (Recommended)

1. Connect your GitHub repository to Vercel
2. Configure environment variables in Vercel dashboard
3. Deploy automatically on push to main branch

### Manual Deployment

1. **Build the application**
   ```bash
   npm run build
   ```

2. **Start production server**
   ```bash
   npm run start
   ```

### Environment Variables for Production

Make sure to set the following environment variables in your production environment:

- `NEXT_PUBLIC_API_URL` - Production API URL
- `NEXT_PUBLIC_WS_URL` - Production WebSocket URL
- `NEXT_PUBLIC_ENVIRONMENT` - Set to "production"

## 🔄 Development Workflow

### Code Style

- **TypeScript**: Strict mode enabled
- **ESLint**: Code linting with Next.js rules
- **Prettier**: Code formatting
- **Husky**: Git hooks for pre-commit checks

### Git Workflow

1. Create feature branch from `main`
2. Make changes following coding standards
3. Write tests for new features
4. Run linting and type checking
5. Submit pull request

### Commit Messages

Follow conventional commit format:

```
type(scope): description

feat(campaigns): add AI content generation
fix(auth): resolve token refresh issue
docs(readme): update installation instructions
```

## 📚 Resources

- [Next.js Documentation](https://nextjs.org/docs)
- [React Documentation](https://react.dev)
- [TypeScript Handbook](https://www.typescriptlang.org/docs)
- [Tailwind CSS Documentation](https://tailwindcss.com/docs)
- [Zustand Documentation](https://github.com/pmndrs/zustand)

## 🤝 Contributing

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests for new functionality
5. Ensure all tests pass
6. Submit a pull request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🆘 Support

For support and questions:

- Check the [documentation](docs/)
- Open an [issue](https://github.com/your-repo/issues)
- Contact the development team

---

**SkyMail AI** - Intelligent Email Marketing Automation
