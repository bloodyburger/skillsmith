# Marketing Research Data Sources Reference
## [AGGREGATED]

> **Source Attribution:** This reference file is a curated directory of research
> data sources, not an expert-backed framework file. No single authority is
> attributed. Sources are organized by research use case and validated for
> accessibility and relevance. Last reviewed: February 2026.

---

## § 7.1 Market Size and Industry Data

Use these sources when conducting TAM/SAM/SOM analysis (see MARKET-SIZING.md § 4.1) or industry-level research for Porter's Five Forces (see COMPETITIVE-ANALYSIS.md § 1.1).

| Source | Best For | Access | Notes |
|--------|----------|--------|-------|
| **Statista** | Quick stats, infographics, market forecasts | Freemium | Good starting point; cite the original source behind the stat when possible |
| **IBISWorld** | US and international industry reports | Paid | Deep industry analysis with five-year forecasts, cost structure breakdowns |
| **Gartner** | Technology markets, vendor evaluation | Paid | Magic Quadrants, market guides, hype cycles |
| **Forrester** | B2B tech, customer experience | Paid | Wave reports, market sizing, buyer journey research |
| **IDC** | IT spending, hardware/software markets | Paid | Worldwide trackers, spending guides |
| **Grand View Research** | Market size forecasts across industries | Paid | Broad coverage, useful for TAM top-down estimates |
| **Markets and Markets** | Technology and adjacent markets | Paid | Growth projections, segment breakdowns |
| **Precedence Research** | Emerging tech and healthcare markets | Freemium | Free executive summaries with market size figures |

**Practical Note:** For top-down TAM calculations, cross-reference at least two paid analyst sources (e.g., Gartner + IDC for tech) or one analyst source plus one government data source. Single-source TAM figures are unreliable.

---

## § 7.2 Company-Specific Data

Use these sources when building competitor profiles, battlecards, or when conducting competitive intelligence for The Scout mode.

| Source | Type | Access | Notes |
|--------|------|--------|-------|
| **SEC EDGAR** | 10-K, 10-Q, S-1 filings | Free | US public companies. S-1 filings for pre-IPO companies contain TAM claims and competitive landscape disclosures |
| **Companies House** | UK company filings | Free | UK registered companies, annual accounts |
| **Crunchbase** | Funding rounds, valuations, investors | Freemium | Best free source for startup and private company funding data |
| **PitchBook** | Private company financials, deal flow | Paid | VC/PE intelligence, more depth than Crunchbase |
| **LinkedIn Sales Navigator** | Company size, hiring velocity, org structure | Paid | Employee count trends as proxy for growth |
| **Owler** | Competitor tracking, revenue estimates | Freemium | Community-sourced revenue estimates (treat as directional, not precise) |
| **Glassdoor** | Internal culture signals, headcount | Free | Employee reviews reveal internal priorities and pain points |
| **BuiltWith / Wappalyzer** | Technology stack detection | Freemium | See what tools a competitor's website runs on |

**Practical Note:** For private companies, triangulate revenue estimates using employee headcount (LinkedIn) x revenue-per-employee benchmarks for the industry. Crunchbase funding data combined with typical burn rates can estimate runway. Neither method is precise, but directional estimates beat no data.

**Cross-Reference:** Competitor profile template in assets/competitor-profile-template.md uses data from these sources to populate each section.

---

## § 7.3 Consumer and Demographic Data

Use these sources when sizing addressable markets (MARKET-SIZING.md § 4.1), building customer personas, or conducting PESTEL macro-environment analysis (MACRO-ENVIRONMENT.md § 5.1).

| Source | Coverage | Access | Notes |
|--------|----------|--------|-------|
| **US Census Bureau** | US demographics, economic census | Free | Population, household, and business statistics. American Community Survey for annual estimates |
| **Bureau of Labor Statistics** | US employment, wages, spending | Free | Consumer Expenditure Survey for spending patterns by demographic |
| **Eurostat** | European Union statistics | Free | EU-wide demographic, economic, and trade data |
| **World Bank Open Data** | Global development indicators | Free | GDP, population, trade for 200+ countries |
| **OECD Data** | Developed economy statistics | Free | Economic indicators, education, health across member nations |
| **Pew Research Center** | US and global public opinion | Free | Survey data, social trends, technology adoption |
| **Nielsen** | Consumer behavior, media measurement | Paid | Retail sales tracking, audience measurement |
| **Euromonitor (Passport)** | Global consumer markets | Paid | Consumer goods market sizes, lifestyle data by country |

**Practical Note:** Government sources (Census, BLS, Eurostat, World Bank) are the gold standard for demographic data used in bottom-up TAM calculations. They're free, methodologically transparent, and carry credibility that paid sources can't match for foundational population/spending figures.

---

## § 7.4 Competitive Intelligence Tools

Use these sources when building VS/comparison pages (VS-COMPARISON-PAGES.md § 6.5 for social proof, § 6.6 for SEO competitive data) or conducting competitive analysis.

### Software Review Platforms

| Source | Use Case | Access | Notes |
|--------|----------|--------|-------|
| **G2** | B2B software reviews, category grids | Free | Grid reports show market position. Review data useful for competitor weakness identification |
| **Capterra** | Software reviews, feature comparisons | Free | Shortlist reports, category browsing |
| **TrustRadius** | B2B reviews with verified buyers | Free | Longer, more detailed reviews than G2/Capterra |
| **Trustpilot** | Consumer-facing brand reviews | Free | Brand perception, service quality signals |
| **Product Hunt** | New product launches, early traction | Free | Useful for tracking emerging competitors |

### Digital Competitive Intelligence

| Source | Use Case | Access | Notes |
|--------|----------|--------|-------|
| **SimilarWeb** | Website traffic estimates, traffic sources | Freemium | Directional traffic data. Free tier gives top-level numbers |
| **SEMrush** | Organic keywords, paid ad data, backlinks | Paid | Competitor keyword gaps, ad copy intelligence |
| **Ahrefs** | Backlink profiles, organic keyword rankings | Paid | Domain authority comparison, content gap analysis |
| **SpyFu** | Competitor PPC history, ad spend estimates | Freemium | Historical ad data, keyword buying patterns |
| **Google Ads Transparency Center** | Active ads by any advertiser | Free | See competitor's current ad creative across Google properties |

**Practical Note:** SimilarWeb traffic data is directional, not precise. Use it for relative comparisons (Competitor A gets roughly 3x the traffic of Competitor B) rather than absolute numbers. Cross-reference with SEMrush/Ahrefs organic traffic estimates for a more reliable picture.

**Cross-Reference:** Battlecard template in assets/battlecard-template.md pulls competitive intelligence from these sources for the "Competitive Landscape" and "Win/Loss Signals" sections.

---

## § 7.5 Industry-Specific Sources

### Technology and SaaS
- **Gartner Hype Cycle** — Emerging technology maturity assessment
- **CB Insights** — Startup ecosystem, funding trends, market maps
- **Stack Overflow Developer Survey** — Developer tool adoption, language trends (annual)
- **State of JS / State of CSS** — Frontend technology adoption surveys (annual)
- **Bessemer Cloud Index** — Public cloud company performance benchmarks
- **OpenView SaaS Benchmarks** — Private SaaS company operating metrics
- **KeyBanc SaaS Survey** — Annual SaaS metrics (ARR growth, NRR, CAC payback)

### Healthcare and Life Sciences
- **CMS (Centers for Medicare & Medicaid Services)** — Medicare/Medicaid enrollment and spending
- **FDA** — Drug approvals, device clearances, recalls
- **WHO Global Health Observatory** — Global health statistics by country
- **IQVIA** — Pharmaceutical market data, prescription trends
- **PubMed / NIH** — Clinical research, epidemiology data

### Financial Services
- **Federal Reserve (FRED)** — Banking data, economic indicators, monetary policy
- **FDIC** — Bank financial statistics, institution data
- **S&P Global Market Intelligence** — Credit ratings, company analytics
- **Bloomberg Terminal** — Real-time financial data (paid, institutional)

### Retail and Consumer Goods
- **NRF (National Retail Federation)** — Retail industry statistics, forecasts
- **NielsenIQ** — Point-of-sale data, shopper panels
- **Euromonitor** — Consumer goods market sizes by category and country
- **US Census Monthly Retail Trade** — Monthly retail sales by category (free)

### Real Estate
- **Zillow Research** — Housing market data, trends
- **CoStar** — Commercial real estate analytics (paid)
- **US Census Building Permits** — Construction activity indicator (free)

---

## § 7.6 News, Trends, and Signals

Use these for PESTEL analysis (MACRO-ENVIRONMENT.md § 5.1) environmental scanning and for identifying emerging competitive threats.

| Source | Type | Use Case |
|--------|------|----------|
| **Google Trends** | Search interest over time | Validate market demand trends, compare brand interest |
| **Exploding Topics** | Emerging trend detection | Identify growing categories before they peak |
| **Glimpse** | Google Trends enhancement | Adds absolute volume and trend predictions to Google Trends |
| **Reddit** | Community sentiment | r/[industry] subreddits for unfiltered user opinions on products and pain points |
| **Hacker News** | Tech community sentiment | Developer and startup community reactions to products and trends |
| **Techmeme** | Tech news aggregation | Track industry moves, acquisitions, product launches |
| **Google News Alerts** | Automated monitoring | Set alerts for competitor names, industry keywords, regulatory changes |
| **Feedly / Inoreader** | RSS aggregation | Monitor competitor blogs, industry publications, analyst feeds |

**Practical Note:** Google Trends shows *relative* search interest, not absolute volume. A term going from 10 searches/month to 20 shows the same trend line as one going from 10,000 to 20,000. Combine with keyword research tools (SEMrush, Ahrefs) for absolute volume context.

---

## § 7.7 Search Strategies

Structured search queries for common research tasks.

### Market Size Data
```
"[industry] market size" site:statista.com
"[industry] TAM" OR "total addressable market"
"[industry] market report" filetype:pdf
"[industry] market size [year]" site:grandviewresearch.com OR site:marketsandmarkets.com
```

### Competitor Financial Data
```
"[competitor]" site:sec.gov (US public company filings)
"[competitor] revenue" OR "annual report" OR "annual revenue"
"[competitor] funding" site:crunchbase.com
"[competitor] S-1" (pre-IPO filing with TAM, competition, financials)
```

### Customer and User Insights
```
"[product category]" site:g2.com/products
"[competitor] review" site:trustradius.com
"[competitor]" site:reddit.com (unfiltered user sentiment)
"why I switched from [competitor]" (switcher testimonials for VS pages)
"[competitor] vs" (discover which comparisons users are searching)
```

### Industry and Regulatory
```
"[industry] regulation" OR "proposed rule" site:gov
"[industry] trends [year]" site:mckinsey.com OR site:bcg.com
"[industry] outlook" filetype:pdf
```

---

## § 7.8 Data Quality Assessment

Before using any data source in research outputs, evaluate against these five criteria.

| Criterion | What to Check | Red Flag |
|-----------|---------------|----------|
| **Recency** | When was the data collected or published? | Data older than 2 years for fast-moving markets (tech, SaaS). Older than 5 years for stable markets |
| **Methodology** | How was it gathered? What's the sample size? | No methodology disclosed, or methodology section is vague |
| **Source Credibility** | Is this a reputable firm? Any conflicts of interest? | Sponsored research by an interested party without disclosure |
| **Consistency** | Does it align with other sources on the same metric? | Dramatic outliers vs other credible sources with no explanation |
| **Granularity** | Does it match your specific market definition? | "Global software market" when you need "US healthcare SaaS for mid-market" |

**Triangulation Rule:** For any critical data point (market size, competitor revenue, growth rate), find at least two independent sources that roughly agree. If sources diverge significantly, note the range and the likely reason for divergence in your output.

**Currency Maintenance:** Data sources change pricing, access models, and availability. When using this reference file, verify that the source still exists and offers the described access level before recommending it to a user.
