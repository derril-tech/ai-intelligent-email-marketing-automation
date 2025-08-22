import { render, screen } from '@testing-library/react'
import HomePage from '../app/page'

// Mock Next.js Image component
jest.mock('next/image', () => ({
  __esModule: true,
  default: (props: any) => {
    // eslint-disable-next-line @next/next/no-img-element
    return <img {...props} />
  },
}))

describe('HomePage', () => {
  it('renders the main heading', () => {
    render(<HomePage />)
    const heading = screen.getByRole('heading', {
      name: /intelligent email marketing automation/i,
    })
    expect(heading).toBeInTheDocument()
  })

  it('renders the hero section', () => {
    render(<HomePage />)
    const heroText = screen.getByText(/next-generation email marketing/i)
    expect(heroText).toBeInTheDocument()
  })

  it('renders the features section', () => {
    render(<HomePage />)
    const featuresHeading = screen.getByText(/why choose skymail ai/i)
    expect(featuresHeading).toBeInTheDocument()
  })

  it('renders navigation links', () => {
    render(<HomePage />)
    const aboutLink = screen.getByRole('link', { name: /about/i })
    const dashboardLink = screen.getByRole('link', { name: /dashboard/i })
    
    expect(aboutLink).toBeInTheDocument()
    expect(dashboardLink).toBeInTheDocument()
  })

  it('renders call-to-action buttons', () => {
    render(<HomePage />)
    const ctaButton = screen.getByRole('button', { name: /get started/i })
    expect(ctaButton).toBeInTheDocument()
  })
})
