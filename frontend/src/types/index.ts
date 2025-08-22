// Core domain types for SkyMail AI frontend

// User and Authentication Types
export interface User {
  id: string;
  email: string;
  firstName: string;
  lastName: string;
  avatar?: string;
  role: UserRole;
  organizationId: string;
  createdAt: string;
  updatedAt: string;
  lastLoginAt?: string;
  isActive: boolean;
  preferences: UserPreferences;
}

export type UserRole = 'admin' | 'manager' | 'editor' | 'viewer';

export interface UserPreferences {
  theme: 'light' | 'dark' | 'system';
  timezone: string;
  language: string;
  notifications: NotificationPreferences;
  dashboard: DashboardPreferences;
}

export interface NotificationPreferences {
  email: boolean;
  push: boolean;
  campaignUpdates: boolean;
  subscriberActivity: boolean;
  systemAlerts: boolean;
}

export interface DashboardPreferences {
  defaultView: 'overview' | 'campaigns' | 'subscribers' | 'analytics';
  widgets: string[];
  refreshInterval: number;
}

// Campaign Types
export interface Campaign {
  id: string;
  name: string;
  description?: string;
  status: CampaignStatus;
  type: CampaignType;
  subject: string;
  content: EmailContent;
  sender: SenderInfo;
  recipients: RecipientList;
  schedule?: CampaignSchedule;
  settings: CampaignSettings;
  analytics: CampaignAnalytics;
  createdAt: string;
  updatedAt: string;
  sentAt?: string;
  completedAt?: string;
}

export type CampaignStatus = 'draft' | 'scheduled' | 'active' | 'paused' | 'completed' | 'cancelled';

export type CampaignType = 'newsletter' | 'promotional' | 'welcome' | 'abandoned_cart' | 're_engagement' | 'custom';

export interface EmailContent {
  html: string;
  text: string;
  templateId?: string;
  variables: Record<string, any>;
  attachments: Attachment[];
}

export interface SenderInfo {
  name: string;
  email: string;
  replyTo?: string;
}

export interface RecipientList {
  id: string;
  name: string;
  type: 'segment' | 'list' | 'manual';
  count: number;
  filters?: SegmentFilter[];
}

export interface SegmentFilter {
  field: string;
  operator: 'equals' | 'contains' | 'starts_with' | 'ends_with' | 'greater_than' | 'less_than' | 'in' | 'not_in';
  value: any;
}

export interface CampaignSchedule {
  type: 'immediate' | 'scheduled' | 'recurring';
  sendAt?: string;
  timezone: string;
  recurring?: RecurringSchedule;
}

export interface RecurringSchedule {
  frequency: 'daily' | 'weekly' | 'monthly';
  interval: number;
  endDate?: string;
  daysOfWeek?: number[];
  dayOfMonth?: number;
}

export interface CampaignSettings {
  trackOpens: boolean;
  trackClicks: boolean;
  trackUnsubscribes: boolean;
  allowResubscribe: boolean;
  maxSendRate: number;
  retryAttempts: number;
  retryDelay: number;
  aiOptimization: boolean;
  personalization: boolean;
}

export interface CampaignAnalytics {
  sent: number;
  delivered: number;
  opened: number;
  clicked: number;
  unsubscribed: number;
  bounced: number;
  complaints: number;
  revenue: number;
  openRate: number;
  clickRate: number;
  clickToOpenRate: number;
  unsubscribeRate: number;
  bounceRate: number;
}

// Subscriber Types
export interface Subscriber {
  id: string;
  email: string;
  firstName?: string;
  lastName?: string;
  phone?: string;
  status: SubscriberStatus;
  source: string;
  tags: string[];
  customFields: Record<string, any>;
  preferences: SubscriberPreferences;
  engagement: SubscriberEngagement;
  createdAt: string;
  updatedAt: string;
  subscribedAt: string;
  unsubscribedAt?: string;
}

export type SubscriberStatus = 'active' | 'unsubscribed' | 'bounced' | 'complained' | 'pending';

export interface SubscriberPreferences {
  emailFrequency: 'daily' | 'weekly' | 'monthly' | 'never';
  categories: string[];
  language: string;
  timezone: string;
}

export interface SubscriberEngagement {
  totalOpens: number;
  totalClicks: number;
  lastOpenAt?: string;
  lastClickAt?: string;
  avgOpenRate: number;
  avgClickRate: number;
  lifetimeValue: number;
  engagementScore: number;
}

// List and Segment Types
export interface List {
  id: string;
  name: string;
  description?: string;
  type: 'manual' | 'imported' | 'api';
  subscriberCount: number;
  tags: string[];
  createdAt: string;
  updatedAt: string;
}

export interface Segment {
  id: string;
  name: string;
  description?: string;
  filters: SegmentFilter[];
  subscriberCount: number;
  isDynamic: boolean;
  createdAt: string;
  updatedAt: string;
}

// Template Types
export interface EmailTemplate {
  id: string;
  name: string;
  description?: string;
  category: string;
  html: string;
  text: string;
  variables: TemplateVariable[];
  thumbnail?: string;
  isDefault: boolean;
  createdAt: string;
  updatedAt: string;
}

export interface TemplateVariable {
  name: string;
  type: 'string' | 'number' | 'boolean' | 'date' | 'array' | 'object';
  required: boolean;
  defaultValue?: any;
  description?: string;
}

// AI and Analytics Types
export interface AIRecommendation {
  id: string;
  type: 'subject_line' | 'content' | 'timing' | 'segment' | 'personalization';
  title: string;
  description: string;
  confidence: number;
  impact: 'low' | 'medium' | 'high';
  implementation: string;
  createdAt: string;
}

export interface AnalyticsReport {
  id: string;
  name: string;
  type: 'campaign' | 'subscriber' | 'revenue' | 'custom';
  dateRange: DateRange;
  metrics: Metric[];
  filters: ReportFilter[];
  createdAt: string;
  updatedAt: string;
}

export interface DateRange {
  start: string;
  end: string;
  granularity: 'hour' | 'day' | 'week' | 'month' | 'quarter' | 'year';
}

export interface Metric {
  name: string;
  value: number;
  previousValue?: number;
  change?: number;
  changePercent?: number;
  trend: 'up' | 'down' | 'stable';
}

export interface ReportFilter {
  field: string;
  operator: string;
  value: any;
}

// File and Attachment Types
export interface Attachment {
  id: string;
  name: string;
  size: number;
  type: string;
  url: string;
  uploadedAt: string;
}

export interface FileUpload {
  id: string;
  name: string;
  size: number;
  type: string;
  status: 'uploading' | 'processing' | 'completed' | 'failed';
  progress: number;
  url?: string;
  error?: string;
}

// API Response Types
export interface ApiResponse<T> {
  data: T;
  message?: string;
  success: boolean;
}

export interface PaginatedResponse<T> {
  data: T[];
  pagination: Pagination;
  total: number;
}

export interface Pagination {
  page: number;
  limit: number;
  total: number;
  totalPages: number;
  hasNext: boolean;
  hasPrev: boolean;
}

// Error Types
export interface ApiError {
  type: string;
  message: string;
  statusCode: number;
  details?: Record<string, any>;
}

// WebSocket Types
export interface WebSocketMessage {
  type: string;
  payload: any;
  timestamp: string;
}

export interface CampaignUpdate {
  campaignId: string;
  status: CampaignStatus;
  analytics: Partial<CampaignAnalytics>;
  timestamp: string;
}

// Form Types
export interface FormField {
  name: string;
  label: string;
  type: 'text' | 'email' | 'password' | 'select' | 'textarea' | 'checkbox' | 'radio' | 'date' | 'number';
  required: boolean;
  placeholder?: string;
  options?: FormOption[];
  validation?: ValidationRule[];
}

export interface FormOption {
  value: string;
  label: string;
}

export interface ValidationRule {
  type: 'required' | 'email' | 'min' | 'max' | 'pattern' | 'custom';
  value?: any;
  message: string;
}

// UI State Types
export interface UIState {
  loading: boolean;
  error?: string;
  success?: string;
}

export interface ModalState {
  isOpen: boolean;
  type?: string;
  data?: any;
}

export interface Toast {
  id: string;
  type: 'success' | 'error' | 'warning' | 'info';
  title: string;
  message?: string;
  duration?: number;
}

// Settings and Configuration Types
export interface Organization {
  id: string;
  name: string;
  domain?: string;
  settings: OrganizationSettings;
  limits: OrganizationLimits;
  createdAt: string;
  updatedAt: string;
}

export interface OrganizationSettings {
  timezone: string;
  currency: string;
  dateFormat: string;
  timeFormat: string;
  branding: BrandingSettings;
  compliance: ComplianceSettings;
}

export interface BrandingSettings {
  logo?: string;
  colors: {
    primary: string;
    secondary: string;
    accent: string;
  };
  fonts: {
    heading: string;
    body: string;
  };
}

export interface ComplianceSettings {
  gdprCompliant: boolean;
  ccpaCompliant: boolean;
  canSpamCompliant: boolean;
  unsubscribeRequired: boolean;
  physicalAddress: string;
}

export interface OrganizationLimits {
  subscribers: number;
  campaignsPerMonth: number;
  emailsPerMonth: number;
  storageGB: number;
  teamMembers: number;
}

// Integration Types
export interface Integration {
  id: string;
  name: string;
  type: 'email_provider' | 'crm' | 'ecommerce' | 'analytics' | 'social' | 'other';
  provider: string;
  status: 'connected' | 'disconnected' | 'error';
  config: Record<string, any>;
  lastSyncAt?: string;
  createdAt: string;
  updatedAt: string;
}

// Webhook Types
export interface Webhook {
  id: string;
  name: string;
  url: string;
  events: WebhookEvent[];
  status: 'active' | 'inactive';
  secret?: string;
  createdAt: string;
  updatedAt: string;
}

export type WebhookEvent = 
  | 'campaign.sent'
  | 'campaign.opened'
  | 'campaign.clicked'
  | 'campaign.bounced'
  | 'campaign.unsubscribed'
  | 'subscriber.added'
  | 'subscriber.updated'
  | 'subscriber.removed';

// Export all types for easy importing
export type {
  User,
  Campaign,
  Subscriber,
  List,
  Segment,
  EmailTemplate,
  AIRecommendation,
  AnalyticsReport,
  Attachment,
  ApiResponse,
  PaginatedResponse,
  ApiError,
  WebSocketMessage,
  CampaignUpdate,
  FormField,
  UIState,
  ModalState,
  Toast,
  Organization,
  Integration,
  Webhook
};
