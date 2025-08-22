// Mock data for SkyMail AI frontend development and testing

import { 
  User, 
  Campaign, 
  Subscriber, 
  List, 
  Segment, 
  EmailTemplate, 
  AIRecommendation,
  AnalyticsReport,
  Metric,
  Organization
} from '@/types';

// Mock Users
export const mockUsers: User[] = [
  {
    id: '1',
    email: 'john.doe@skymail.ai',
    firstName: 'John',
    lastName: 'Doe',
    avatar: '/avatars/john-doe.jpg',
    role: 'admin',
    organizationId: '1',
    createdAt: '2024-01-01T00:00:00Z',
    updatedAt: '2024-01-15T10:30:00Z',
    lastLoginAt: '2024-01-15T09:00:00Z',
    isActive: true,
    preferences: {
      theme: 'dark',
      timezone: 'America/New_York',
      language: 'en',
      notifications: {
        email: true,
        push: true,
        campaignUpdates: true,
        subscriberActivity: false,
        systemAlerts: true
      },
      dashboard: {
        defaultView: 'overview',
        widgets: ['campaigns', 'subscribers', 'analytics'],
        refreshInterval: 300
      }
    }
  },
  {
    id: '2',
    email: 'jane.smith@skymail.ai',
    firstName: 'Jane',
    lastName: 'Smith',
    role: 'manager',
    organizationId: '1',
    createdAt: '2024-01-02T00:00:00Z',
    updatedAt: '2024-01-14T15:20:00Z',
    lastLoginAt: '2024-01-14T14:30:00Z',
    isActive: true,
    preferences: {
      theme: 'light',
      timezone: 'Europe/London',
      language: 'en',
      notifications: {
        email: true,
        push: false,
        campaignUpdates: true,
        subscriberActivity: true,
        systemAlerts: true
      },
      dashboard: {
        defaultView: 'campaigns',
        widgets: ['campaigns', 'analytics'],
        refreshInterval: 600
      }
    }
  }
];

// Mock Campaigns
export const mockCampaigns: Campaign[] = [
  {
    id: '1',
    name: 'Welcome Series - Day 1',
    description: 'First email in our welcome series for new subscribers',
    status: 'active',
    type: 'welcome',
    subject: 'Welcome to SkyMail AI! 🚀',
    content: {
      html: '<h1>Welcome to SkyMail AI!</h1><p>We\'re excited to have you on board.</p>',
      text: 'Welcome to SkyMail AI! We\'re excited to have you on board.',
      templateId: 'welcome-1',
      variables: { firstName: '{{firstName}}', companyName: 'SkyMail AI' },
      attachments: []
    },
    sender: {
      name: 'SkyMail AI Team',
      email: 'hello@skymail.ai',
      replyTo: 'support@skymail.ai'
    },
    recipients: {
      id: '1',
      name: 'New Subscribers',
      type: 'segment',
      count: 1250,
      filters: [
        { field: 'subscribedAt', operator: 'greater_than', value: '2024-01-01T00:00:00Z' }
      ]
    },
    schedule: {
      type: 'immediate',
      timezone: 'UTC'
    },
    settings: {
      trackOpens: true,
      trackClicks: true,
      trackUnsubscribes: true,
      allowResubscribe: true,
      maxSendRate: 1000,
      retryAttempts: 3,
      retryDelay: 300,
      aiOptimization: true,
      personalization: true
    },
    analytics: {
      sent: 1250,
      delivered: 1230,
      opened: 312,
      clicked: 89,
      unsubscribed: 5,
      bounced: 20,
      complaints: 0,
      revenue: 2340,
      openRate: 25.4,
      clickRate: 7.2,
      clickToOpenRate: 28.5,
      unsubscribeRate: 0.4,
      bounceRate: 1.6
    },
    createdAt: '2024-01-15T08:00:00Z',
    updatedAt: '2024-01-15T10:30:00Z',
    sentAt: '2024-01-15T10:30:00Z'
  },
  {
    id: '2',
    name: 'Product Launch Announcement',
    description: 'Announcing our new AI-powered features',
    status: 'draft',
    type: 'promotional',
    subject: '🚀 New AI Features: Transform Your Email Marketing',
    content: {
      html: '<h1>New AI Features</h1><p>Discover how AI can transform your email marketing.</p>',
      text: 'New AI Features: Discover how AI can transform your email marketing.',
      templateId: 'product-launch',
      variables: { productName: 'AI Personalization', discount: '20%' },
      attachments: []
    },
    sender: {
      name: 'SkyMail AI',
      email: 'product@skymail.ai',
      replyTo: 'product@skymail.ai'
    },
    recipients: {
      id: '2',
      name: 'Active Users',
      type: 'segment',
      count: 8900,
      filters: [
        { field: 'lastOpenAt', operator: 'greater_than', value: '2024-01-01T00:00:00Z' }
      ]
    },
    settings: {
      trackOpens: true,
      trackClicks: true,
      trackUnsubscribes: true,
      allowResubscribe: true,
      maxSendRate: 1000,
      retryAttempts: 3,
      retryDelay: 300,
      aiOptimization: true,
      personalization: true
    },
    analytics: {
      sent: 0,
      delivered: 0,
      opened: 0,
      clicked: 0,
      unsubscribed: 0,
      bounced: 0,
      complaints: 0,
      revenue: 0,
      openRate: 0,
      clickRate: 0,
      clickToOpenRate: 0,
      unsubscribeRate: 0,
      bounceRate: 0
    },
    createdAt: '2024-01-14T16:00:00Z',
    updatedAt: '2024-01-15T09:15:00Z'
  },
  {
    id: '3',
    name: 'Weekly Newsletter #12',
    description: 'Weekly roundup of email marketing tips and trends',
    status: 'completed',
    type: 'newsletter',
    subject: '📧 This Week in Email Marketing + AI Tips',
    content: {
      html: '<h1>This Week in Email Marketing</h1><p>Latest trends and AI-powered tips.</p>',
      text: 'This Week in Email Marketing: Latest trends and AI-powered tips.',
      templateId: 'newsletter',
      variables: { weekNumber: '12', year: '2024' },
      attachments: []
    },
    sender: {
      name: 'SkyMail AI Newsletter',
      email: 'newsletter@skymail.ai',
      replyTo: 'newsletter@skymail.ai'
    },
    recipients: {
      id: '3',
      name: 'Newsletter Subscribers',
      type: 'list',
      count: 8900
    },
    schedule: {
      type: 'scheduled',
      sendAt: '2024-01-10T14:00:00Z',
      timezone: 'UTC'
    },
    settings: {
      trackOpens: true,
      trackClicks: true,
      trackUnsubscribes: true,
      allowResubscribe: true,
      maxSendRate: 1000,
      retryAttempts: 3,
      retryDelay: 300,
      aiOptimization: false,
      personalization: false
    },
    analytics: {
      sent: 8900,
      delivered: 8750,
      opened: 2136,
      clicked: 534,
      unsubscribed: 12,
      bounced: 150,
      complaints: 2,
      revenue: 8900,
      openRate: 24.4,
      clickRate: 6.1,
      clickToOpenRate: 25.0,
      unsubscribeRate: 0.1,
      bounceRate: 1.7
    },
    createdAt: '2024-01-08T10:00:00Z',
    updatedAt: '2024-01-10T14:00:00Z',
    sentAt: '2024-01-10T14:00:00Z',
    completedAt: '2024-01-10T16:00:00Z'
  }
];

// Mock Subscribers
export const mockSubscribers: Subscriber[] = [
  {
    id: '1',
    email: 'alice@example.com',
    firstName: 'Alice',
    lastName: 'Johnson',
    phone: '+1-555-0123',
    status: 'active',
    source: 'website_signup',
    tags: ['premium', 'engaged'],
    customFields: {
      company: 'Tech Corp',
      industry: 'Technology',
      annualRevenue: '1000000'
    },
    preferences: {
      emailFrequency: 'weekly',
      categories: ['newsletter', 'product-updates'],
      language: 'en',
      timezone: 'America/New_York'
    },
    engagement: {
      totalOpens: 45,
      totalClicks: 12,
      lastOpenAt: '2024-01-15T08:30:00Z',
      lastClickAt: '2024-01-14T15:20:00Z',
      avgOpenRate: 85.2,
      avgClickRate: 22.1,
      lifetimeValue: 1250,
      engagementScore: 92
    },
    createdAt: '2024-01-01T10:00:00Z',
    updatedAt: '2024-01-15T08:30:00Z',
    subscribedAt: '2024-01-01T10:00:00Z'
  },
  {
    id: '2',
    email: 'bob@example.com',
    firstName: 'Bob',
    lastName: 'Smith',
    status: 'active',
    source: 'api_import',
    tags: ['new', 'trial'],
    customFields: {
      company: 'Startup Inc',
      industry: 'E-commerce'
    },
    preferences: {
      emailFrequency: 'daily',
      categories: ['product-updates', 'promotions'],
      language: 'en',
      timezone: 'America/Los_Angeles'
    },
    engagement: {
      totalOpens: 8,
      totalClicks: 2,
      lastOpenAt: '2024-01-14T12:15:00Z',
      lastClickAt: '2024-01-13T09:45:00Z',
      avgOpenRate: 65.0,
      avgClickRate: 15.0,
      lifetimeValue: 0,
      engagementScore: 45
    },
    createdAt: '2024-01-10T14:00:00Z',
    updatedAt: '2024-01-14T12:15:00Z',
    subscribedAt: '2024-01-10T14:00:00Z'
  }
];

// Mock Lists
export const mockLists: List[] = [
  {
    id: '1',
    name: 'Newsletter Subscribers',
    description: 'Main newsletter list for all subscribers',
    type: 'manual',
    subscriberCount: 15420,
    tags: ['newsletter', 'main'],
    createdAt: '2024-01-01T00:00:00Z',
    updatedAt: '2024-01-15T10:00:00Z'
  },
  {
    id: '2',
    name: 'Product Updates',
    description: 'Subscribers interested in product updates',
    type: 'imported',
    subscriberCount: 8900,
    tags: ['product', 'updates'],
    createdAt: '2024-01-05T00:00:00Z',
    updatedAt: '2024-01-14T16:00:00Z'
  },
  {
    id: '3',
    name: 'Premium Users',
    description: 'Premium subscription users',
    type: 'api',
    subscriberCount: 3200,
    tags: ['premium', 'paying'],
    createdAt: '2024-01-08T00:00:00Z',
    updatedAt: '2024-01-15T09:00:00Z'
  }
];

// Mock Segments
export const mockSegments: Segment[] = [
  {
    id: '1',
    name: 'High Engagement Users',
    description: 'Users with high open and click rates',
    filters: [
      { field: 'avgOpenRate', operator: 'greater_than', value: 50 },
      { field: 'avgClickRate', operator: 'greater_than', value: 10 }
    ],
    subscriberCount: 4200,
    isDynamic: true,
    createdAt: '2024-01-01T00:00:00Z',
    updatedAt: '2024-01-15T10:00:00Z'
  },
  {
    id: '2',
    name: 'Recent Subscribers',
    description: 'Users who subscribed in the last 30 days',
    filters: [
      { field: 'subscribedAt', operator: 'greater_than', value: '2023-12-15T00:00:00Z' }
    ],
    subscriberCount: 1250,
    isDynamic: true,
    createdAt: '2024-01-01T00:00:00Z',
    updatedAt: '2024-01-15T10:00:00Z'
  },
  {
    id: '3',
    name: 'Inactive Users',
    description: 'Users who haven\'t opened emails in 90 days',
    filters: [
      { field: 'lastOpenAt', operator: 'less_than', value: '2023-10-15T00:00:00Z' }
    ],
    subscriberCount: 2100,
    isDynamic: true,
    createdAt: '2024-01-01T00:00:00Z',
    updatedAt: '2024-01-15T10:00:00Z'
  }
];

// Mock Email Templates
export const mockTemplates: EmailTemplate[] = [
  {
    id: '1',
    name: 'Welcome Email',
    description: 'Standard welcome email for new subscribers',
    category: 'welcome',
    html: '<h1>Welcome {{firstName}}!</h1><p>We\'re excited to have you on board.</p>',
    text: 'Welcome {{firstName}}! We\'re excited to have you on board.',
    variables: [
      { name: 'firstName', type: 'string', required: true, description: 'Subscriber\'s first name' },
      { name: 'companyName', type: 'string', required: false, defaultValue: 'SkyMail AI', description: 'Company name' }
    ],
    thumbnail: '/templates/welcome-email.jpg',
    isDefault: true,
    createdAt: '2024-01-01T00:00:00Z',
    updatedAt: '2024-01-15T10:00:00Z'
  },
  {
    id: '2',
    name: 'Product Launch',
    description: 'Template for product launch announcements',
    category: 'promotional',
    html: '<h1>{{productName}} is Here!</h1><p>Get {{discount}} off today.</p>',
    text: '{{productName}} is Here! Get {{discount}} off today.',
    variables: [
      { name: 'productName', type: 'string', required: true, description: 'Product name' },
      { name: 'discount', type: 'string', required: false, defaultValue: '20%', description: 'Discount percentage' }
    ],
    thumbnail: '/templates/product-launch.jpg',
    isDefault: false,
    createdAt: '2024-01-05T00:00:00Z',
    updatedAt: '2024-01-14T16:00:00Z'
  }
];

// Mock AI Recommendations
export const mockAIRecommendations: AIRecommendation[] = [
  {
    id: '1',
    type: 'subject_line',
    title: 'Optimize Subject Line for Higher Open Rates',
    description: 'Your subject line could be more engaging. Try adding urgency or personalization.',
    confidence: 0.85,
    impact: 'high',
    implementation: 'Add "Limited Time" or use subscriber\'s first name',
    createdAt: '2024-01-15T10:00:00Z'
  },
  {
    id: '2',
    type: 'timing',
    title: 'Send at Optimal Time for Your Audience',
    description: 'Based on your subscribers\' behavior, sending at 10 AM EST yields 23% higher open rates.',
    confidence: 0.92,
    impact: 'medium',
    implementation: 'Schedule campaigns for 10 AM EST',
    createdAt: '2024-01-15T09:30:00Z'
  },
  {
    id: '3',
    type: 'segment',
    title: 'Create High-Value Customer Segment',
    description: 'Identify and target your most engaged subscribers for premium campaigns.',
    confidence: 0.78,
    impact: 'high',
    implementation: 'Create segment: open rate > 50% AND click rate > 10%',
    createdAt: '2024-01-15T09:00:00Z'
  }
];

// Mock Analytics Reports
export const mockAnalyticsReports: AnalyticsReport[] = [
  {
    id: '1',
    name: 'Monthly Performance Report',
    type: 'campaign',
    dateRange: {
      start: '2024-01-01T00:00:00Z',
      end: '2024-01-31T23:59:59Z',
      granularity: 'day'
    },
    metrics: [
      { name: 'Total Emails Sent', value: 45600, trend: 'up' },
      { name: 'Open Rate', value: 23.4, previousValue: 21.2, change: 2.2, changePercent: 10.4, trend: 'up' },
      { name: 'Click Rate', value: 4.2, previousValue: 3.8, change: 0.4, changePercent: 10.5, trend: 'up' },
      { name: 'Revenue', value: 45600, previousValue: 38900, change: 6700, changePercent: 17.2, trend: 'up' }
    ],
    filters: [],
    createdAt: '2024-01-15T10:00:00Z',
    updatedAt: '2024-01-15T10:00:00Z'
  }
];

// Mock Organization
export const mockOrganization: Organization = {
  id: '1',
  name: 'SkyMail AI',
  domain: 'skymail.ai',
  settings: {
    timezone: 'UTC',
    currency: 'USD',
    dateFormat: 'MM/DD/YYYY',
    timeFormat: '12h',
    branding: {
      logo: '/logo.png',
      colors: {
        primary: '#3B82F6',
        secondary: '#1F2937',
        accent: '#10B981'
      },
      fonts: {
        heading: 'Inter',
        body: 'Inter'
      }
    },
    compliance: {
      gdprCompliant: true,
      ccpaCompliant: true,
      canSpamCompliant: true,
      unsubscribeRequired: true,
      physicalAddress: '123 Main St, City, State 12345'
    }
  },
  limits: {
    subscribers: 100000,
    campaignsPerMonth: 1000,
    emailsPerMonth: 1000000,
    storageGB: 100,
    teamMembers: 50
  },
  createdAt: '2024-01-01T00:00:00Z',
  updatedAt: '2024-01-15T10:00:00Z'
};

// Dashboard Stats
export const mockDashboardStats = {
  totalCampaigns: 24,
  activeCampaigns: 8,
  totalSubscribers: 15420,
  avgOpenRate: 23.4,
  avgClickRate: 4.2,
  totalRevenue: 45600,
  growthRate: 12.5,
  topPerformingCampaign: 'Welcome Series - Day 1',
  recentActivity: [
    { type: 'campaign_sent', message: 'Welcome Series - Day 1 sent to 1,250 subscribers', timestamp: '2024-01-15T10:30:00Z' },
    { type: 'subscriber_added', message: '150 new subscribers added', timestamp: '2024-01-15T09:15:00Z' },
    { type: 'campaign_created', message: 'Product Launch Announcement created', timestamp: '2024-01-15T08:45:00Z' }
  ]
};

// Export all mock data
export {
  mockUsers,
  mockCampaigns,
  mockSubscribers,
  mockLists,
  mockSegments,
  mockTemplates,
  mockAIRecommendations,
  mockAnalyticsReports,
  mockOrganization,
  mockDashboardStats
};
