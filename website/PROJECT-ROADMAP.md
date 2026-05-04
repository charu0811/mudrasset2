# 🏗️ Mundra Asset - Multi-Page Website Roadmap

## 📁 Project Structure

```
website/
├── index.html                    ✅ Homepage (redesigned with dark theme + gold)
├── about-us.html                 📝 About Us page
├── contact.html                  📝 Contact page  
├── pages/
│   ├── services/
│   │   ├── financial-planning.html
│   │   ├── mutual-funds.html
│   │   ├── tax-planning.html
│   │   ├── life-insurance.html
│   │   ├── health-insurance.html
│   │   ├── estate-planning.html
│   │   ├── trading-services.html
│   │   └── portfolio-management.html
│   ├── products/
│   │   ├── mutual-funds.html
│   │   ├── bonds.html
│   │   ├── corporate-fixed-deposits.html
│   │   ├── national-pension-system.html
│   │   └── portfolio-management-services.html
│   ├── calculators/
│   │   ├── sip-calculator.html
│   │   ├── retirement-calculator.html
│   │   ├── inflation-calculator.html
│   │   ├── goal-planning-calculator.html
│   │   ├── sip-delay-calculator.html
│   │   ├── sip-step-up-calculator.html
│   │   ├── siplumpsum-calculator.html
│   │   ├── stp-calculator.html
│   │   ├── swp-calculator.html
│   │   ├── child-future-calculator.html
│   │   └── smart-retirement-planner.html
│   └── legal/
│       ├── privacy-policy.html
│       ├── terms-of-use.html
│       ├── commission-disclosure.html
│       └── fund-selection-policy.html
├── assets/
│   └── images/
├── css/
│   └── shared-styles.css
└── js/
    └── navigation.js
```

## 🎨 Design System

**Color Palette:**
- Primary Gold: #C9A962
- Secondary Gold: #E8D4A0
- Accent Gold: #B89650
- Dark BG: #0F1419
- Darker BG: #080A0F
- Card BG: #1A1F2E

**Typography:**
- Headings: Outfit (700-800 weight)
- Body: Inter (400 weight)

**Components:**
- Dark glassmorphism cards
- Gold gradient accents
- Professional stock imagery
- Responsive navigation
- Sticky header
- Smooth scrolling

## 📄 Page Priority

### Phase 1: Core Pages (Immediate)
1. ✅ Homepage - Done
2. 📝 About Us - Essential company info
3. 📝 Contact - Lead generation
4. 📝 Services Overview - Main offerings

### Phase 2: Service Pages
- Financial Planning
- Mutual Funds  
- Tax Planning
- Life & Health Insurance

### Phase 3: Tools
- SIP Calculator
- Retirement Calculator
- Other financial calculators

### Phase 4: Legal & Support
- Privacy Policy
- Terms of Use
- Commission Disclosure

## 🔗 Navigation Structure

**Main Menu:**
- Home
- Who We Are ▼
  - About Us
  - Privacy Policy
  - Commission Disclosure
  - Terms of Use
  - Fund Selection Policy
- Our Offerings ▼
  - Financial Planning
  - Mutual Funds
  - Tax Planning
  - Life Insurance
  - Health Insurance
  - Estate Planning
  - Trading Services
  - Portfolio Management
- Calculators ▼
  - SIP Calculator
  - Retirement Planner
  - Inflation Calculator
  - Goal Planning Calculator
- Contact

## 📋 Content Sources

- Original content: `mundraasset.com/` folder
- Design template: `ideal website/` (BeFinance5 structure)
- Redesigned homepage: `website/index.html`

## 🚀 Implementation Notes

**Shared Components:**
- Header/Nav component (reusable across all pages)
- Footer component (consistent across site)
- Dark theme CSS variables
- Mobile responsive breakpoints

**Key Features:**
- All pages use dark theme with gold accents
- Professional stock images from Unsplash
- Fully responsive design
- Smooth page transitions
- Working contact forms
- Functional calculators (JavaScript-based)

## ✅ Completed
- ✅ Homepage with dark theme + gold + stock images
- ✅ Responsive navigation structure
- ✅ Design system established

## 📝 Next Steps
1. Create about-us.html with company information
2. Create contact.html with form and details
3. Build service pages template
4. Add calculator functionality
5. Create legal pages
6. Test all navigation links
7. Optimize for mobile
8. Add meta tags and SEO
