# EMEA Industries Market Intelligence Tool

A CLI tool that identifies and prioritizes enterprise AI adoption opportunities across EMEA markets. Built to demonstrate strategic territory planning for Anthropic's EMEA Industries Account Executive role.

## What It Does

**Problem:** An Enterprise AE covering EMEA Industries needs to identify which companies are actively adopting AI, prioritize outreach, and prepare tailored account briefs — across dozens of verticals and geographies.

**Solution:** This tool automates the intelligence-gathering workflow:

```
emea-intel analyze prospects --top-n 10          # Who's adopting AI fastest?
emea-intel analyze brief "Shell"                 # Deep account intelligence
emea-intel analyze compare --countries GB,DE,FR  # Which market is hottest?
emea-intel analyze competitive                   # Who's using which AI vendor?
emea-intel export csv --format salesforce        # Push to CRM
```

## Quick Start

```bash
# Install
cd emea-intel
pip install -e .

# Initialize and seed with 20 EMEA enterprise companies
python -m emea_intel db init
python -m emea_intel db seed

# Explore
python -m emea_intel search companies --country GB
python -m emea_intel analyze prospects --top-n 10
python -m emea_intel analyze brief "Shell"
```

## Features

### 1. Prospect Scoring & Ranking
Scores companies 0-100 on AI adoption activity using a weighted algorithm:
- **Signal count** — how many AI-related signals detected
- **Recency** — are signals from last 30, 90, or 180 days
- **Diversity** — multiple signal types (hiring, partnerships, product launches) = deeper adoption
- **Competitive engagement** — mentions of AI vendors (OpenAI, Anthropic, Google AI)
- **Company size** — Fortune 500 rank, employee count

### 2. Account Intelligence Briefs
Detailed, actionable briefs for the top 5 prospects:
- AI adoption maturity assessment with evidence
- Specific Anthropic/Claude use cases tailored to the company
- Talking points for first meeting (referencing actual signals)
- Competitive landscape analysis
- Recommended outreach approach
- Risk factors and potential objections

Pre-generated briefs available for: **Shell, Siemens, BP, Roche, HSBC**

With an Anthropic API key, generates live briefs for any company using `--live` flag.

### 3. Real-Time Data Collection
- **GDELT** — free global news API, pulls live articles about AI adoption
- **RSS feeds** — curated energy and tech industry feeds
- Matches articles to known companies and stores as signals

### 4. Competitive Intelligence
Tracks which companies mention which AI vendors:
- OpenAI, Anthropic, Google AI, Cohere, Mistral, AWS Bedrock, Azure OpenAI
- Sentiment analysis (positive/neutral/negative)
- Context snippets for each mention

### 5. Market Comparison
Side-by-side analysis across geographies or industries:
- Signal counts, average scores, top companies per segment
- Identifies which markets show strongest AI adoption

### 6. CRM Export
Salesforce and HubSpot-compatible CSV export with:
- Company name, website, country, industry
- AI adoption score, signal count, recency
- Hot/Warm/Cold rating

## Architecture

```
emea-intel/
  src/emea_intel/
    cli/           # Typer CLI commands (db, search, collect, analyze, export)
    collectors/    # Data collection (GDELT, RSS, extensible via BaseCollector)
    analysis/      # Signal scorer (offline), Claude-powered briefs, comparator
    db/            # SQLite schema, repositories, seed data, cached briefs
    output/        # Rich tables, panels, CSV export
```

**Key design decisions:**
- **Offline-first** — scoring and search work without any API key
- **Modular collectors** — BaseCollector ABC makes adding new data sources trivial
- **Cached briefs** — pre-generated for demo, live generation with API key
- **CRM-ready** — exports map directly to Salesforce/HubSpot field names

## Tech Stack

| Component | Technology | Why |
|-----------|-----------|-----|
| CLI Framework | Typer | Type hints, auto-completion, great DX |
| Output | Rich | Beautiful terminal tables and panels |
| Database | SQLite | Zero setup, single file, ships with Python |
| LLM | Claude API (Anthropic) | Structured output, accuracy for enterprise use |
| News Data | GDELT DOC 2.0 | Free, global, no API key required |
| Data Validation | Pydantic | Type safety, structured Claude output |

## The 20 Target Companies

Curated across EMEA verticals relevant to Anthropic's Industries team:

| Vertical | Companies |
|----------|-----------|
| Energy | Shell, BP, TotalEnergies, Equinor, ADNOC, Saudi Aramco, SBM Offshore, Octopus Energy |
| Manufacturing | Siemens, Rolls-Royce, Volvo Group |
| Financial Services | HSBC |
| Healthcare | Roche |
| Retail | Tesco, Carrefour |
| Chemicals | BASF |
| Transportation | Maersk |
| Telecom | Deutsche Telekom |
| Construction | Vinci |
| Mining | Anglo American |

## CLI Reference

```
emea-intel db init                                  # Create database
emea-intel db seed                                  # Load 20 companies + signals
emea-intel db stats                                 # Database statistics

emea-intel search companies [--country GB] [--industry energy]
emea-intel search signals [--company Shell] [--type ai_initiative]

emea-intel collect news [--country GB] [--query "AI"] [--max 50]
emea-intel collect rss [--category energy]
emea-intel collect status

emea-intel analyze prospects [--country GB] [--industry energy] [--top-n 10]
emea-intel analyze brief "Shell" [--live]
emea-intel analyze compare --countries GB,DE,FR
emea-intel analyze compare --industries energy,manufacturing
emea-intel analyze competitive [--vendor anthropic]

emea-intel export csv [--format salesforce|hubspot|generic] [--output file.csv]
```

## Why I Built This

I'm applying for Anthropic's Enterprise Account Executive, EMEA Industries role. This tool demonstrates:

1. **Territory understanding** — I know the EMEA enterprise landscape across Energy, Manufacturing, Healthcare, and other verticals
2. **Strategic prospecting** — systematic approach to identifying and prioritizing accounts based on data signals, not just gut feel
3. **Product knowledge** — I understand Claude's strengths (accuracy, safety, structured output) and how to position them against competitors
4. **Builder mindset** — I don't just sell technology, I build with it. This tool was built using Claude Code.
5. **Enterprise sales thinking** — the account briefs include competitive positioning, risk factors, and recommended approaches that reflect real enterprise sales methodology

## About Me

**David Contreras** — 15 years enterprise sales in Energy (Total, Polarcus, TGS). Currently managing 20+ carbon removal startups at Imperial College London. Combining deep industry expertise with hands-on AI building capability.

## License

MIT
