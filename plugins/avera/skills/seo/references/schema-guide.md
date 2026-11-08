# Schema Guide

Last checked: November 2026. Google retires rich result types without much notice. Before telling a client a type is supported or retired, check Google's Search Gallery (developers.google.com/search/docs/appearance/structured-data/search-gallery).

Parts adapted from claude-seo by AgriciDaniel (MIT License). See THIRD_PARTY_NOTICES.md at the repo root.

## Rules

- Use JSON-LD in the page's server-rendered HTML.
- Use only real, verifiable details: name, address, phone, hours, ABN, licences. Take them from the company brain, the client or their GBP. Leave a clearly marked placeholder for anything unknown. Never invent ratings, reviews or prices.
- Schema is not a direct ranking factor. It helps Google and AI systems understand the business and can earn rich results. Say that plainly to clients.
- Never mark up reviews the business collected through gated or incentivised requests unless the incentive is clearly disclosed on the page.

## Which types to use

**Recommend freely:** Organization, LocalBusiness (and its subtypes), Service, WebSite, WebPage, BreadcrumbList, Article, BlogPosting, Person, ProfilePage, ContactPage, Review, AggregateRating, Product, Offer, Event, VideoObject, ImageObject, JobPosting.

**No rich result, keep only if useful:** FAQPage. Google no longer shows FAQ rich results for general business sites. Existing markup does no harm; do not add it expecting a SERP feature. Use QAPage only for genuine user question and answer pages.

**Do not recommend:** HowTo (rich results removed 2023), SpecialAnnouncement, CourseInfo, EstimatedSalary, LearningVideo, ClaimReview, VehicleListing, Practice Problem.

## LocalBusiness subtype

Pick the most specific subtype that fits. Examples for Avera's typical clients:

| Business | Subtype |
|----------|---------|
| Plumber | Plumber |
| Electrician | Electrician |
| Builder, carpenter | GeneralContractor or HomeAndConstructionBusiness |
| Roofer | RoofingContractor |
| HVAC | HVACBusiness |
| Painter | HousePainter |
| Landscaper, gardener | HomeAndConstructionBusiness, with a clear `description` |
| Locksmith | Locksmith |
| Cleaner | HomeAndConstructionBusiness or ProfessionalService |
| Accountant | AccountingService |
| Lawyer | LegalService (not Attorney) |
| Dentist, clinic | Dentist, MedicalClinic |
| Cafe, restaurant | CafeOrCoffeeShop, Restaurant |
| Marketing agency (Avera) | ProfessionalService |

Service area businesses (no shopfront): include `areaServed` with named suburbs or regions and leave out `streetAddress` if the address is hidden on GBP. Keep `addressLocality`, `addressRegion` and `postalCode` if they are public.

Multi-location: one LocalBusiness per location page, each with a unique `@id`, linked to the main Organization with `parentOrganization`.

## Validation checklist

- `@context` and `@type` present on every block.
- Required properties for the type present (for LocalBusiness: `name`, `address`).
- Absolute URLs, not relative.
- Dates in ISO 8601 (YYYY-MM-DD).
- `telephone` in international format (+61...).
- `geo` coordinates to at least 5 decimal places.
- Name, address and phone match the website footer and GBP exactly.
- No placeholder text left in the live markup.
- Test with Google's Rich Results Test and the Schema Markup Validator (validator.schema.org).

## Templates (Australia)

### LocalBusiness (service area)

```json
{
  "@context": "https://schema.org",
  "@type": "Plumber",
  "@id": "https://example.com.au/#business",
  "name": "[Business name exactly as on GBP]",
  "url": "https://example.com.au/",
  "logo": "https://example.com.au/logo.png",
  "image": "https://example.com.au/team-photo.jpg",
  "telephone": "+61 3 0000 0000",
  "email": "[email]",
  "address": {
    "@type": "PostalAddress",
    "addressLocality": "[Suburb]",
    "addressRegion": "VIC",
    "postalCode": "[Postcode]",
    "addressCountry": "AU"
  },
  "areaServed": [
    { "@type": "Place", "name": "[Suburb 1]" },
    { "@type": "Place", "name": "[Region]" }
  ],
  "openingHoursSpecification": [
    {
      "@type": "OpeningHoursSpecification",
      "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"],
      "opens": "07:00",
      "closes": "17:00"
    }
  ],
  "sameAs": [
    "[Google Business Profile URL]",
    "[Facebook URL]",
    "[Instagram URL]"
  ]
}
```

### Service (on each service page)

```json
{
  "@context": "https://schema.org",
  "@type": "Service",
  "name": "[Service name]",
  "serviceType": "[Service type]",
  "provider": { "@id": "https://example.com.au/#business" },
  "areaServed": [{ "@type": "Place", "name": "[Suburb or region]" }],
  "description": "[One or two sentence plain description]"
}
```

### Article or BlogPosting

```json
{
  "@context": "https://schema.org",
  "@type": "BlogPosting",
  "headline": "[Title]",
  "author": { "@type": "Person", "name": "[Real author name]" },
  "datePublished": "[YYYY-MM-DD]",
  "dateModified": "[YYYY-MM-DD]",
  "image": "[Absolute image URL]",
  "publisher": { "@id": "https://example.com.au/#business" }
}
```

## Output

For a schema check, give a table (schema found, type, status, issues), the fixes, and ready-to-paste JSON-LD for anything missing.
