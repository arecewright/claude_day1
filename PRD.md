# Product Requirements Document: ARR Retention Dashboard

## Overview

**Product Name:** RetainIQ
**Version:** 1.0
**Date:** January 2026
**Author:** Product Team

---

## Problem Statement

SaaS companies struggle to understand and predict customer retention patterns. Without clear visibility into Annual Recurring Revenue (ARR) retention metrics, businesses:

- Fail to identify at-risk accounts before churn occurs
- Cannot quantify the financial impact of retention efforts
- Lack cohort-level insights to improve customer success strategies
- Miss opportunities to expand revenue within existing accounts

---

## Product Vision

RetainIQ provides SaaS leaders with a real-time, actionable dashboard that transforms raw subscription data into retention intelligence—enabling proactive intervention and predictable revenue growth.

---

## Target Users

| User Type | Primary Need |
|-----------|--------------|
| VP of Customer Success | Track team performance against retention targets |
| CFO / Finance Leader | Forecast ARR and understand revenue leakage |
| CEO / Founder | Board-ready retention metrics at a glance |
| RevOps Manager | Operational insights to optimize processes |

---

## Core Features

### 1. ARR Retention Metrics Dashboard

**Net Revenue Retention (NRR)**
- Real-time NRR calculation with trend analysis
- Breakdown by expansion, contraction, and churn
- Benchmarking against industry standards

**Gross Revenue Retention (GRR)**
- Logo retention vs. dollar retention comparison
- Monthly and annual views
- Cohort segmentation

### 2. Cohort Analysis

- Visual cohort retention matrices
- Filter by signup date, plan type, company size, industry
- Identify best and worst performing customer segments
- Track improvement over time

### 3. Churn Risk Scoring

- ML-powered health scores for each account
- Early warning indicators based on:
  - Product usage decline
  - Support ticket patterns
  - Payment issues
  - Engagement metrics
- Prioritized at-risk account list

### 4. Revenue Waterfall

- Visual ARR bridge showing:
  - Starting ARR
  - New business
  - Expansion revenue
  - Contraction
  - Churn
  - Ending ARR
- Drill-down by segment, rep, or time period

### 5. Forecasting & Scenarios

- Predictive ARR modeling
- "What-if" scenario planning
- Confidence intervals on projections
- Impact modeling for retention initiatives

### 6. Alerts & Automation

- Configurable alerts for:
  - Accounts dropping below health threshold
  - Unusual churn patterns
  - Retention target misses
- Slack/email notifications
- Workflow triggers to CRM

---

## Integrations

| Category | Platforms |
|----------|-----------|
| Billing | Stripe, Chargebee, Recurly, Zuora |
| CRM | Salesforce, HubSpot |
| Product Analytics | Mixpanel, Amplitude, Pendo |
| Support | Zendesk, Intercom |
| Data Warehouse | Snowflake, BigQuery, Redshift |

---

## Success Metrics

| Metric | Target |
|--------|--------|
| Time to first insight | < 15 minutes from signup |
| User activation (view 3+ dashboards) | 80% in first week |
| Weekly active usage | 60% of licensed users |
| Customer NPS | > 50 |

---

## Technical Requirements

- SOC 2 Type II compliance
- SSO support (SAML, OKTA, Google)
- Role-based access control
- API access for custom integrations
- 99.9% uptime SLA
- Data refresh frequency: hourly minimum

---

## Pricing Model

| Tier | ARR Range | Price |
|------|-----------|-------|
| Startup | < $1M ARR | $299/mo |
| Growth | $1M - $10M ARR | $799/mo |
| Scale | $10M - $50M ARR | $1,999/mo |
| Enterprise | > $50M ARR | Custom |

---

## Roadmap

**Phase 1 (MVP):** Core dashboard, NRR/GRR metrics, basic cohorts
**Phase 2:** Churn risk scoring, integrations expansion
**Phase 3:** Forecasting, scenario modeling
**Phase 4:** AI-powered recommendations, benchmarking

---

## Competitive Landscape

| Competitor | Strength | Our Differentiation |
|------------|----------|---------------------|
| ChartMogul | Established brand | Deeper CS workflows |
| Baremetrics | Simple UI | More sophisticated analysis |
| Gainsight | Enterprise features | Faster time-to-value, better pricing |
| Custom BI | Flexible | Purpose-built, no SQL required |

---

## Open Questions

1. Should we offer a free tier for very early-stage startups?
2. What is the minimum data history required for meaningful insights?
3. How do we handle complex billing scenarios (usage-based, hybrid)?

---

## Appendix

### Key Definitions

- **ARR:** Annual Recurring Revenue - the annualized value of active subscriptions
- **NRR:** Net Revenue Retention - (Starting ARR + Expansion - Contraction - Churn) / Starting ARR
- **GRR:** Gross Revenue Retention - (Starting ARR - Contraction - Churn) / Starting ARR
- **Cohort:** A group of customers who started within the same time period
