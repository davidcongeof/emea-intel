"""Pre-generated account briefs for top prospects. Cached for zero-API-cost demo."""

CACHED_BRIEFS = {
    "shell": {
        "company_name": "Shell plc",
        "industry_context": "Shell is one of the world's largest integrated energy companies, undergoing a major transition from traditional oil & gas toward renewables, hydrogen, and low-carbon solutions. As a Fortune Global 500 #6 company with 86,000 employees and operations across 70+ countries, their technology decisions set industry standards. AI is becoming critical for Shell across upstream optimization, trading, carbon management, and customer-facing energy services.",
        "ai_adoption_summary": "Shell is in the 'scaling' phase of AI adoption — well past experimentation and actively deploying AI across multiple business units. Evidence: they've hired a VP of AI and Digital Innovation (Jan 2026), expanded their Microsoft AI partnership for predictive maintenance, and are integrating generative AI into their trading operations for market analysis and contract review. The breadth of signals across hiring, partnerships, and product deployment indicates a mature, well-funded AI program with executive sponsorship.",
        "key_signals": [
            "[Jan 2026] Hiring VP of AI and Digital Innovation reporting to CTO — signals executive-level commitment and budget allocation",
            "[Dec 2025] Generative AI deployed in trading operations for market analysis and contract review — high-value, production use case",
            "[Nov 2025] Expanded Microsoft partnership for AI-powered predictive maintenance across upstream operations — indicates cloud-first AI strategy",
            "Active evaluation of both OpenAI and Anthropic APIs — competitive window is open now",
            "AI team specifically testing Claude for technical document analysis and safety report review — direct Anthropic opportunity"
        ],
        "potential_use_cases": [
            "Claude for automated safety report analysis in upstream operations — Shell processes thousands of HSE reports annually, and Claude's accuracy and reduced hallucination rate is critical for safety-critical document analysis",
            "API-powered contract review in trading operations — Claude could process ISDA agreements, supply contracts, and trading confirmations with structured extraction",
            "Technical knowledge base assistant — Claude as an internal expert on Shell's vast corpus of engineering standards, well data, and operational procedures",
            "Carbon accounting document processing — automated extraction and classification of emissions data from supplier reports across the value chain",
            "Customer-facing energy advisory — Claude-powered assistant for Shell's B2B customers on energy optimization and procurement"
        ],
        "talking_points": [
            "Reference their VP of AI hire: 'I noticed Shell recently brought on a VP of AI — that suggests you're scaling your AI capabilities. We're seeing similar patterns at other energy majors where Claude is being deployed for safety-critical document analysis.'",
            "Lead with safety and accuracy: 'Your team has been testing Claude for safety report review — that's exactly where our constitutional AI approach delivers the most value. In safety-critical applications, reducing hallucinations isn't optional.'",
            "Address the competitive dynamic: 'I understand you're evaluating multiple LLM providers. What we're hearing from other energy companies is that the choice often comes down to use-case fit — Claude tends to win on accuracy and safety for document-heavy workflows.'",
            "Connect to their trading AI initiative: 'Your trading team's work with generative AI for contract review is fascinating. We have specific enterprise features for structured data extraction that might complement what they're building.'",
            "Tie to industry transformation: 'As Shell accelerates the energy transition, the volume of regulatory, environmental, and technical documentation is growing exponentially. How is your team thinking about scaling document processing?'"
        ],
        "competitive_landscape": "Shell is actively evaluating both OpenAI and Anthropic. Their Microsoft partnership suggests Azure OpenAI is embedded in some workstreams, particularly around predictive maintenance. However, Shell's AI team is independently testing Claude specifically for technical document analysis and safety report review — areas where accuracy and reduced hallucination risk are paramount. This suggests dissatisfaction with GPT-4's reliability for safety-critical applications. The competitive window is open, and Anthropic should position Claude's safety-first approach as the differentiator for Shell's most sensitive use cases.",
        "recommended_approach": "Target the newly hired VP of AI and Digital Innovation as the primary contact — they'll be building their strategy and evaluating vendors in their first 90 days. Lead with a technical demo focused on safety report analysis (their team is already testing this). Offer a proof-of-concept on a specific document processing workflow in upstream operations. Timing is ideal: new AI leadership + active vendor evaluation = high receptivity.",
        "risk_factors": [
            "Deep Microsoft/Azure relationship may create platform lock-in pressure — Shell could default to Azure OpenAI for convenience even if Claude performs better",
            "Shell's procurement process is notoriously long (6-12 months for enterprise contracts) — need executive sponsorship to accelerate",
            "Internal AI team may prefer open-source models (Llama, Mistral) for cost control at scale — position Claude's accuracy premium against total cost of errors in safety-critical applications"
        ],
    },
    "roche": {
        "company_name": "Roche Holding",
        "industry_context": "Roche is the world's largest biotech company and a leader in both pharmaceuticals and diagnostics, headquartered in Basel, Switzerland. With 100,000 employees and ~EUR 60B in revenue, they are at the forefront of personalized healthcare. AI is transforming drug discovery, clinical trial design, and diagnostics — areas where Roche has massive datasets and complex document workflows that LLMs can accelerate.",
        "ai_adoption_summary": "Roche is in the 'scaling' phase of AI adoption, with a particular focus on drug discovery and clinical operations. Their recent deployment of AI-powered molecular simulation (reducing drug development timelines by 30%) demonstrates production-grade AI usage, not just experimentation. The active evaluation of Claude for clinical trial document processing suggests they're expanding LLM use beyond R&D into regulatory and operational workflows — a strong signal of growing AI maturity.",
        "key_signals": [
            "[Jan 2026] AI-powered molecular simulation reducing drug development timelines by 30% — production AI deployment with measurable ROI",
            "[Jan 2026] Actively evaluating Claude for clinical trial document processing — direct Anthropic opportunity in a regulated workflow",
            "Pharma industry under pressure to accelerate drug development — AI is a strategic imperative, not optional"
        ],
        "potential_use_cases": [
            "Clinical trial document processing — Claude for automated analysis of clinical study reports (CSRs), informed consent forms, and regulatory submissions across 100+ countries",
            "Regulatory submission assistant — Claude to help prepare and review FDA/EMA submissions, cross-referencing against regulatory guidelines and prior submissions",
            "Medical literature monitoring — automated screening and summarization of published research relevant to Roche's therapeutic areas",
            "Pharmacovigilance report processing — Claude for structured extraction of adverse event data from safety reports, case narratives, and medical records",
            "Internal knowledge management — Claude-powered search across Roche's vast corpus of research data, SOPs, and clinical protocols"
        ],
        "talking_points": [
            "Lead with their clinical trial evaluation: 'I understand your team is evaluating Claude for clinical trial document processing. That's one of our strongest use cases in pharma — Claude's accuracy is critical when regulatory compliance is at stake.'",
            "Reference the drug development acceleration: 'Your AI-powered molecular simulation work cutting development timelines by 30% is impressive. We're seeing similar companies extend those gains into clinical operations and regulatory workflows with Claude.'",
            "Emphasize regulated industry fit: 'In pharma, hallucination risk isn't just a quality issue — it's a compliance issue. Claude's constitutional AI approach was designed specifically for high-stakes applications where accuracy is non-negotiable.'",
            "Connect to competitive pressure: 'As the industry accelerates AI adoption in drug development, the competitive advantage is shifting to companies that can deploy AI safely across the full pipeline — from discovery through regulatory submission.'"
        ],
        "competitive_landscape": "Roche is evaluating Claude specifically for clinical trial document processing, suggesting they see Anthropic as a strong fit for regulated, accuracy-critical workflows. No strong signals of competing LLM vendor lock-in detected. Given Roche's emphasis on precision and safety in healthcare, Claude's positioning on reduced hallucination and responsible AI aligns naturally. The primary competition may be from specialized pharma AI platforms (e.g., Veeva Vault, IQVIA) rather than other general-purpose LLMs.",
        "recommended_approach": "Target the team already evaluating Claude for clinical trial documents — they're warm leads. Offer a structured proof-of-concept on clinical study report analysis with measurable accuracy metrics. Roche's Swiss headquarters means EMEA-first engagement. Emphasize data residency, GDPR compliance, and Anthropic's responsible AI commitments — these matter enormously in pharma.",
        "risk_factors": [
            "Pharmaceutical procurement is heavily regulated with extensive vendor qualification processes — expect 6-9 month sales cycle",
            "Roche may require on-premise or private cloud deployment for sensitive clinical data — need to address data residency early",
            "Specialized pharma AI platforms (Veeva, IQVIA) may be perceived as lower-risk alternatives despite narrower capabilities"
        ],
    },
    "siemens": {
        "company_name": "Siemens AG",
        "industry_context": "Siemens is Europe's largest industrial manufacturing conglomerate with 320,000 employees, operating across digital industries, smart infrastructure, and mobility. As a Fortune Global 500 #47 company headquartered in Munich, their technology decisions influence the entire European manufacturing sector. Siemens is positioning itself as a 'technology company' rather than a traditional manufacturer — AI is central to this transformation, particularly in industrial automation, digital twins, and smart building management.",
        "ai_adoption_summary": "Siemens is in an advanced 'scaling' phase and arguably approaching 'mature' AI adoption. The launch of their Industrial Copilot powered by generative AI (Dec 2025) represents a product-level commitment to LLMs — not just internal use but embedding AI into their customer-facing products. The expansion of AI R&D centers across Germany (Jan 2026) signals sustained, growing investment. With 4 detected signals across product launches, R&D investment, and real GDELT news coverage, Siemens shows the highest signal diversity in our database.",
        "key_signals": [
            "[Dec 2025] Launched Industrial Copilot powered by generative AI — embedding LLMs directly into industrial products for customers",
            "[Jan 2026] Expanding AI R&D centers across Munich and Berlin — sustained investment in AI capabilities",
            "[Jan 2026] GDELT coverage of Nvidia-Siemens industrial AI collaboration — validation of AI strategy at industry level",
            "Industrial Copilot currently built on OpenAI GPT-4 — but Siemens is exploring Anthropic Claude for safety-critical industrial documentation"
        ],
        "potential_use_cases": [
            "Safety-critical industrial documentation — Claude for analysis and generation of technical safety documentation in manufacturing environments where accuracy is life-or-death",
            "Industrial Copilot alternative or complement — Claude as a second LLM option for Siemens' Industrial Copilot, offering customers choice and reducing single-vendor dependency",
            "Engineering code generation and review — Claude for PLC programming, SCADA configuration, and industrial control system code generation with safety validation",
            "Supply chain document processing — Claude for automated processing of supplier certifications, compliance documents, and quality reports across Siemens' global supply chain",
            "Technical knowledge base for field engineers — Claude-powered assistant accessing Siemens' vast library of product manuals, service bulletins, and troubleshooting guides"
        ],
        "talking_points": [
            "Address the OpenAI dependency directly: 'Your Industrial Copilot is impressive. We're seeing other industrial companies explore multi-LLM strategies to reduce single-vendor risk — Claude could serve as a complementary or alternative engine for safety-critical workflows.'",
            "Lead with safety: 'In industrial applications, an AI hallucination isn't just wrong — it could be dangerous. Claude's constitutional AI approach was built for exactly this kind of high-stakes environment. That's likely why your team is already exploring Claude for safety-critical documentation.'",
            "Reference the R&D expansion: 'Your investment in AI R&D centers across Germany signals serious commitment. We'd love to work with your research teams on benchmarking Claude against GPT-4 for industrial use cases — we typically win on accuracy and safety metrics.'",
            "Connect to the platform opportunity: 'As Siemens embeds AI into more products, the underlying LLM choice becomes a platform decision. We can discuss enterprise terms that scale across multiple Siemens product lines.'"
        ],
        "competitive_landscape": "Siemens has a strong existing relationship with OpenAI — their Industrial Copilot is built on GPT-4 technology. However, the fact that Siemens is independently exploring Claude for safety-critical industrial documentation suggests they recognize limitations in GPT-4 for high-stakes applications. This is a classic 'second vendor' opportunity: Siemens is unlikely to rip out OpenAI, but they may adopt Claude for use cases where safety and accuracy are paramount. Position Anthropic as the enterprise choice for safety-critical industrial AI.",
        "recommended_approach": "Pursue a dual-track strategy: (1) Target the AI R&D teams in Munich and Berlin who are already evaluating Claude — offer technical benchmarking support, and (2) Engage at the business unit level with Siemens Digital Industries, where Industrial Copilot is housed, to discuss multi-LLM strategy. The strongest angle is safety-critical differentiation — don't try to displace OpenAI broadly, instead win the safety-sensitive use cases first.",
        "risk_factors": [
            "Deep existing OpenAI partnership may limit willingness to introduce a competing LLM vendor — position as complementary, not replacement",
            "Siemens may prefer to build proprietary AI models for core industrial IP — their R&D investment suggests long-term self-sufficiency goals",
            "Enterprise procurement at a 320,000-employee company is complex — need to identify the right decision-making unit across business units"
        ],
    },
    "bp": {
        "company_name": "BP plc",
        "industry_context": "BP is a major integrated energy company undergoing an aggressive transition toward low-carbon energy, with 65,000 employees and operations spanning oil & gas, renewables, EV charging, and convenience retail. As Fortune Global 500 #13, BP's AI investments are significant and focused on operational efficiency, carbon management, and accelerating the energy transition. Their 'Reimagining Energy' strategy positions technology and AI as core enablers.",
        "ai_adoption_summary": "BP is in the 'active deployment' phase of AI adoption, with clear executive sponsorship and significant budget allocation. Their $100M investment in AI and digital transformation (Jan 2026) demonstrates board-level commitment. The launch of an AI-driven carbon tracking platform (Oct 2025) shows production deployment of AI for a strategically critical use case. BP's approach appears focused on operational AI (exploration, production optimization) and sustainability AI (carbon tracking, emissions management) — both areas where LLMs can add significant value.",
        "key_signals": [
            "[Jan 2026] $100M investment in AI and digital transformation across exploration and production — major budget signal",
            "[Oct 2025] Launched AI-driven carbon tracking platform across supply chain — production deployment for strategic priority",
            "[Jan 2026] Deploying Azure OpenAI Service for internal productivity tools — indicates cloud-AI adoption in progress",
            "Carbon management and energy transition create massive document processing needs — regulatory filings, sustainability reports, ESG disclosures"
        ],
        "potential_use_cases": [
            "Carbon and sustainability reporting — Claude for automated processing and generation of ESG disclosures, carbon accounting reports, and regulatory submissions across jurisdictions",
            "Exploration and production document analysis — Claude for processing geological surveys, well reports, and subsurface data documentation at scale",
            "HSE (Health, Safety, Environment) report processing — automated analysis of incident reports, safety audits, and compliance documentation across global operations",
            "Contract and procurement automation — Claude for reviewing energy trading agreements, supplier contracts, and joint venture documentation",
            "Internal productivity and knowledge management — Claude-powered assistant for BP employees to access policies, procedures, and technical documentation"
        ],
        "talking_points": [
            "Reference the $100M investment: 'BP's $100M commitment to AI and digital transformation is the kind of investment that needs the right technology foundation. We'd like to discuss how Claude can maximize ROI for your most accuracy-sensitive workflows.'",
            "Lead with carbon management: 'Your AI-driven carbon tracking platform is pioneering work. As ESG reporting requirements grow more complex across jurisdictions, Claude can help automate the document processing and regulatory compliance side — where accuracy and auditability are essential.'",
            "Address the Azure OpenAI deployment: 'I understand BP is using Azure OpenAI for internal productivity. We see many enterprises adopt a multi-LLM strategy — Claude for accuracy-critical workflows like safety and compliance, and OpenAI for general productivity. They're complementary.'",
            "Connect to energy transition: 'The energy transition is generating an unprecedented volume of regulatory, environmental, and financial documentation. How is BP thinking about scaling document processing as the complexity grows?'"
        ],
        "competitive_landscape": "BP is actively deploying Azure OpenAI Service for internal productivity tools, indicating a Microsoft-centric cloud AI strategy. However, the relationship appears focused on general productivity rather than safety-critical applications. Anthropic's opportunity is in the high-accuracy, high-stakes workflows: HSE reporting, carbon accounting, regulatory compliance, and exploration data analysis. Position Claude as the enterprise choice for use cases where getting it wrong has real consequences — safety, regulatory, and financial.",
        "recommended_approach": "Target BP's digital transformation leadership — the $100M investment means there's an active team evaluating technologies. Lead with carbon management and sustainability reporting as the entry use case, as it aligns with BP's strategic priority and has clear document processing needs. Offer a proof-of-concept on ESG disclosure processing or HSE report analysis. Timing is good: large budget allocation + active AI deployment = receptive to vendor conversations.",
        "risk_factors": [
            "Strong Azure/Microsoft relationship may create procurement inertia — BP may default to Azure OpenAI for simplicity",
            "BP is under significant cost pressure — need to demonstrate clear ROI, not just technology capability",
            "Internal AI team ($100M budget suggests substantial headcount) may prefer building custom solutions over vendor products"
        ],
    },
    "hsbc": {
        "company_name": "HSBC Holdings",
        "industry_context": "HSBC is one of the world's largest banking and financial services organizations, with 220,000 employees, operations in 62 countries, and a dominant position in Asia-Pacific and EMEA trade finance. As Fortune Global 500 #21, HSBC processes enormous volumes of financial documents, regulatory filings, and customer interactions. The banking sector faces intense regulatory scrutiny and compliance costs — AI is being adopted primarily to reduce operational risk, improve compliance efficiency, and enhance customer experience.",
        "ai_adoption_summary": "HSBC is in the 'active deployment' phase with a strong focus on operational AI for fraud detection and compliance. Their AI-powered fraud detection system, which reduced false positives by 70% across EMEA operations (Dec 2025), demonstrates production-grade AI with measurable business impact. The emphasis on reducing false positives — rather than just detecting fraud — shows sophisticated AI maturity. HSBC's approach is data-driven and operational rather than experimental, suggesting they're ready for LLM adoption in document-heavy workflows.",
        "key_signals": [
            "[Dec 2025] AI-powered fraud detection deployed globally, reducing false positives by 70% in EMEA — production AI with massive operational impact",
            "Google Cloud AI partnership for fraud detection models — indicates cloud-AI adoption with specific vendor relationship",
            "Banking industry under intense KYC/AML regulatory pressure — creating enormous document processing demand",
            "HSBC's trade finance business generates massive volumes of letters of credit, bills of lading, and compliance documents"
        ],
        "potential_use_cases": [
            "Trade finance document processing — Claude for automated review of letters of credit, bills of lading, and trade compliance documents, reducing manual processing from days to minutes",
            "KYC/AML compliance document review — Claude for analyzing customer due diligence documentation, sanctions screening narratives, and suspicious activity reports",
            "Regulatory reporting automation — Claude for processing and generating regulatory submissions across multiple jurisdictions (FCA, ECB, HKMA, etc.)",
            "Customer correspondence and complaint analysis — automated classification, routing, and response drafting for customer communications across HSBC's global operations",
            "Internal audit and control testing — Claude for reviewing audit documentation, control test results, and compliance evidence across business lines"
        ],
        "talking_points": [
            "Lead with their fraud detection success: 'Your 70% reduction in fraud false positives is exceptional results. We're seeing banks extend that kind of AI success into document-heavy compliance workflows — KYC, AML, trade finance — where Claude's accuracy directly reduces regulatory risk.'",
            "Address trade finance opportunity: 'HSBC's trade finance business processes millions of documents annually. Claude can automate letter of credit review with the accuracy and auditability that regulators require. Would your trade finance operations team be open to exploring this?'",
            "Emphasize regulatory compliance: 'In banking, AI errors in compliance workflows can mean regulatory fines. Claude's approach to reducing hallucinations is specifically designed for environments where accuracy isn't optional — exactly the kind of applications HSBC is deploying.'",
            "Connect to multi-jurisdiction challenge: 'Operating across 62 countries means 62 regulatory regimes. Claude can help standardize compliance document processing across jurisdictions while adapting to local requirements.'"
        ],
        "competitive_landscape": "HSBC has an existing Google Cloud AI partnership, primarily for fraud detection models. This suggests their AI infrastructure is Google Cloud-centric, though this doesn't preclude adopting Claude through the Anthropic API or Google Cloud's Vertex AI (which offers Claude). The competitive angle may actually be complementary: Google Cloud for infrastructure and traditional ML models, Claude for generative AI and document processing workflows. No direct OpenAI signals detected, which may indicate HSBC has concerns about data security with Microsoft/OpenAI — a positive signal for Anthropic's positioning.",
        "recommended_approach": "Approach through the compliance and operations leadership rather than the technology team — frame Claude as a compliance cost reduction tool, not just AI technology. Trade finance document processing is the strongest entry point: high volume, high value, and directly tied to revenue. Consider the Google Cloud Vertex AI channel as a distribution path, since HSBC is already a Google Cloud customer. Emphasize Anthropic's data handling policies and SOC 2 compliance — banking CISOs need this reassurance.",
        "risk_factors": [
            "Banking regulatory requirements for AI model explainability and auditability may slow adoption — need to address model governance early in conversations",
            "HSBC's Google Cloud relationship may mean they prefer accessing Claude through Vertex AI rather than direct — potentially lower margin but easier adoption path",
            "Large bank procurement and vendor risk assessment processes are extremely lengthy (9-18 months) — need senior sponsorship to accelerate"
        ],
    },
}
