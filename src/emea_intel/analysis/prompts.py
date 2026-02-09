"""Centralized prompt templates for Claude API calls."""

ENTITY_EXTRACTION_PROMPT = """You are an enterprise technology market intelligence analyst specializing in EMEA markets.

Analyze this {source_type} and extract structured information about AI and technology adoption signals.

Context: This was found while researching {company_name} in the {industry} industry in {country}.

Text:
{text}

Extract the following. If information is not present, use null. Do not hallucinate or infer beyond what the text states.

Return a JSON object with these fields:
- signal_type: one of "ai_initiative", "partnership", "investment", "product_launch", "executive_hire", "job_posting", "patent", "regulatory", "earnings_mention"
- confidence: float 0.0-1.0, how confident are you this is a real AI adoption signal
- relevance_score: float 0.0-1.0, how relevant is this to enterprise AI adoption
- summary: one sentence summary of the signal
- technologies_mentioned: list of specific AI/ML technologies mentioned
- competitive_vendors: list of AI vendors mentioned (e.g. "openai", "anthropic", "google_ai", "cohere", "mistral", "aws_bedrock", "azure_openai")
- sentiment_toward_ai: "positive", "neutral", or "negative"
- use_cases: list of specific AI use cases mentioned (e.g. "predictive maintenance", "document processing")
"""

ACCOUNT_BRIEF_PROMPT = """You are preparing an account intelligence brief for an Anthropic Enterprise Account Executive prospecting {company_name}.

The AE sells Claude (Anthropic's AI assistant) to enterprises across EMEA. They need actionable intelligence for their first outreach.

COMPANY PROFILE:
{company_profile}

AI SIGNALS DETECTED (last 6 months):
{signals}

COMPETITIVE VENDOR MENTIONS:
{competitive}

Generate a comprehensive but concise account brief with these sections. Be specific and actionable — this is for a real sales conversation.

Return a JSON object with these fields:
- company_name: string
- industry_context: 2-3 sentences on the company's position in their industry and why AI matters to them
- ai_adoption_summary: 3-4 sentences assessing their AI maturity level (early/exploring/scaling/mature) with evidence
- key_signals: list of 3-5 most important signals with dates, ranked by actionability
- potential_use_cases: list of 3-5 specific Anthropic/Claude use cases relevant to this company (be specific: e.g. "Claude for automated safety report analysis in upstream operations" not just "document processing")
- talking_points: list of 3-5 conversation starters for the first meeting, referencing specific signals
- competitive_landscape: 2-3 sentences on which AI vendors they're already working with and what this means for Anthropic's positioning
- recommended_approach: 2-3 sentences on the best channel, timing, and angle for outreach
- risk_factors: list of 2-3 potential objections or blockers
"""

COMPARISON_NARRATIVE_PROMPT = """You are an EMEA market intelligence analyst comparing AI adoption across market segments.

COMPARISON DATA:
{comparison_data}

Write a concise 3-4 paragraph market comparison narrative. Focus on:
1. Which segment shows stronger AI adoption signals and why
2. Key differences in adoption patterns (use cases, maturity, investment level)
3. Implications for an Anthropic sales team targeting these segments
4. Specific opportunities or gaps in each segment

Be specific, reference the data, and provide actionable insights.
"""
