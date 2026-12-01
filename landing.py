"""Landing pages: three service pages and four Delhi NCR pages (Dec 2026).

One template (templates/landing.html) renders every page here, and the JSON-LD
is built from the same dicts (schema_graph below), so the price a person reads
and the price a crawler reads can never drift apart.

Rules this file follows - keep them when editing:
  * Every claim must be something the owner can defend on a call. No invented
    metrics, no "best rated", no review stars we cannot source.
  * Answer first. The first sentence of every section and every FAQ answer is
    the fact; the explanation comes after. Language models quote the first
    sentence and stop.
  * FAQ answers stay between 40 and 60 words (tests/test_landing.py checks).
  * City pages carry city-specific substance, not the city name swapped into
    shared copy. That swap is exactly what the competing Delhi pages do.
"""
import json

SITE_URL = "https://agenticaiautomation.co"
ORG_ID = f"{SITE_URL}/#organization"

# ---------------------------------------------------------------------------
# Ground truth - owner-confirmed facts (brief of 2026-12-01).
# ---------------------------------------------------------------------------
FACTS = {
    "start_price": 35000,
    "start_price_label": "₹35,000",
    "businesses": "20+",
    "location": "Faridabad, Haryana (Delhi NCR)",
    "stack": ["n8n", "LangGraph", "Python", ".NET", "PostgreSQL",
              "vector databases", "RAG pipelines", "custom AI agents", "RPA (UiPath)",
              "webhooks", "WhatsApp Business API"],
}

# Signature delivery method. Step 1 is the existing free 45-minute audit,
# renamed for what actually happens in it.
PROCESS = [
    {"name": "T-shirt sizing audit",
     "text": "A free 45-minute call where we size the process S, M, L or XL by "
             "counting its steps, systems, users and exceptions. The size sets the "
             "price band before anyone writes a line of code."},
    {"name": "Strategy and scope blueprint",
     "text": "A written document of your workflow as it is, what the software will "
             "do, what it will not do, the price and the delivery date."},
    {"name": "Owner sign-off",
     "text": "The business owner approves the blueprint line by line. Nothing is "
             "built that is not in it, which is how scope creep is removed rather "
             "than managed."},
    {"name": "Build and handover",
     "text": "We build exactly what was signed, demo it every week, and hand over the "
             "code in your own repository with 30 days of defect fixing."},
]

SIZES = [
    {"size": "S", "scope": "One module for one team, e.g. gate entry, job cards or a lead pipeline",
     "price": "From ₹35,000", "time": "20 working days"},
    {"size": "M", "scope": "Two to three connected modules, e.g. orders + stock + billing",
     "price": "From ₹80,000", "time": "Fixed in the blueprint"},
    {"size": "L", "scope": "A department-wide system with role-based logins and reports",
     "price": "From ₹1,30,000", "time": "Fixed in the blueprint"},
    {"size": "XL", "scope": "Several departments or sites, integrations with Tally, payment "
                            "gateways and WhatsApp", "price": "From ₹3,00,000",
     "time": "Fixed in the blueprint"},
]

# Written reviews. 3-4 owners have agreed; add each one ONLY once the signed
# text is in hand: {"author", "role", "company", "service", "text", "date"}.
# Nothing renders, and no Review schema ships, while this list is empty.
REVIEWS = [
    {"author": "Gagan", "role": "Owner", "company": "Lettstart Design",
     "service": "ai-agents-rpa-automation", "date": "2026-12-01",
     "text": "Agentic AI Automation built our admin dashboard and linked it to an AI agent. They understood what we needed and delivered it."},
    {"author": "Mr. Patel", "role": "Owner", "company": "Khushi Diagnostic Centre",
     "service": "custom-erp-crm-development", "date": "2026-12-01",
     "text": "They built custom software for our diagnostic centre around how we actually work, not a generic template."},
    {"author": "Himanshi", "role": "Owner", "company": "Haus Infra Engineering",
     "service": "whatsapp-erp-automation-suite", "date": "2026-12-01",
     "text": "They built our online portfolio with bookings that sync automatically to our calendar."},
    {"author": "Giriraj", "role": "Owner", "company": "EuroNex Automotive",
     "service": "custom-erp-crm-development", "date": "2026-12-01",
     "text": "They built and deployed our garage booking system and inventory management on our own server."},
]

# Named client builds, owner-confirmed 2026-12-01. Shown as work done, not as
# reviews: quoted review text lives in REVIEWS above.
CLIENT_BUILDS = [
    {"client": "Khushi Diagnostic Centre", "place": "Ahmedabad", "owner": "Mr. Patel",
     "url": "https://khushidiagnosticcentre.com/",
     "built": "Custom software to run the diagnostic centre",
     "pages": ["custom-erp-crm-development", "delhi-ncr"]},
    {"client": "EuroNex Automotive", "place": "Quebec, Canada", "owner": "Giriraj",
     "built": "Garage booking system and inventory management, deployed on a VPS",
     "pages": ["custom-erp-crm-development", "delhi-ncr"]},
    {"client": "Lettstart Design", "place": "", "owner": "Gagan",
     "built": "Admin dashboard linked to an AI agent",
     "pages": ["ai-agents-rpa-automation", "delhi-ncr"]},
    {"client": "Haus Infra Engineering", "place": "", "owner": "Himanshi",
     "built": "Online portfolio with auto-booking synced to the calendar",
     "pages": ["whatsapp-erp-automation-suite", "delhi-ncr"]},
]

FOUNDER = {
    "name": "Jai Bhagwan",
    "job_title": "Founder",
    "same_as": ["https://www.linkedin.com/in/jai-bhagwan-rpa/"],
    "about": "11 years in enterprise IT, 9 in RPA and AI automation; UiPath certified; "
             "formerly a UiPath Technical Architect.",
}

SERVICE_LINKS = [
    {"label": "Custom ERP & CRM development", "url": "/services/custom-erp-crm-development"},
    {"label": "WhatsApp ERP & automation suite", "url": "/services/whatsapp-erp-automation-suite"},
    {"label": "AI agents & RPA automation", "url": "/services/ai-agents-rpa-automation"},
]
NCR_LINKS = [
    {"label": "Delhi NCR", "url": "/delhi-ncr"},
    {"label": "Faridabad", "url": "/faridabad"},
    {"label": "Gurugram", "url": "/gurgaon"},
    {"label": "Noida", "url": "/noida"},
]

# Buyer's checklist - used on the NCR hub. Each line is a test the reader can
# run on any agency in under a minute, ours included.
CHECKLIST = [
    ("Is the price on the page?", "A range you can see before the call, not 'contact us for a quote'."),
    ("Where is the office, really?", "A Delhi page from a company headquartered in another state is a content page, not a local team."),
    ("Who owns the code?", "It should be in your repository from the first commit, not hosted on the agency's account."),
    ("Is the scope written before work starts?", "A signed document of what will and will not be built is what stops a ₹1 lakh project becoming ₹4 lakh."),
    ("Can you check their numbers?", "'200+ clients' and '4.9 stars from 87 reviews' mean nothing without names or a review platform link."),
    ("Who pays for WhatsApp and AI usage?", "Meta and model providers should bill you directly. A markup hidden in a monthly fee grows with every message."),
    ("What happens after handover?", "Defect fixing for a fixed period, and support that is optional, not a lock-in retainer."),
]


def _faq(q, a):
    return {"q": q, "a": a}


# ---------------------------------------------------------------------------
# Pages
# ---------------------------------------------------------------------------
PAGES = {
    # ---------------- Service: custom ERP / CRM -----------------------------
    "custom-erp-crm-development": {
        "path": "/services/custom-erp-crm-development",
        "kind": "service",
        "kicker": "Custom ERP & CRM",
        "title": "Custom ERP & CRM Development in Delhi NCR | From ₹35,000",
        "description": "Custom ERP and CRM for manufacturers, warehouses and service "
                       "firms in Delhi NCR. From ₹35,000, T-shirt sized, owner-approved "
                       "scope, code in your repo.",
        "h1": "Custom ERP and CRM software, from ₹35,000.",
        "answer": "Agentic AI Automation builds custom ERP and CRM software for "
                  "manufacturers, warehouses and service businesses from Faridabad, "
                  "Delhi NCR. Builds start at ₹35,000. Every project is T-shirt sized, "
                  "written up as a scope blueprint and signed off by the owner before "
                  "coding starts. The code is delivered to your own repository.",
        "facts": [
            ("Price by size", "S from ₹35,000 · M from ₹80,000 · L from ₹1.3L · XL from ₹3L"),
            ("Size S delivery", "20 working days, once the owner's inputs are in"),
            ("Built for", "Manufacturers, warehouses, distributors and service firms with 10–500 staff"),
            ("Modules", "Orders, inventory, production, purchase and gate entry, billing, CRM, tasks, reports"),
            ("Integrations", "Your existing ERP, Tally, payment links, WhatsApp Business API, email, spreadsheets"),
            ("Stack", "Python, .NET, PostgreSQL, n8n, webhooks"),
            ("Ownership", "Source code in your repository; hosting on your account"),
            ("Clients so far", "20+ businesses served"),
        ],
        "service_type": "Custom ERP and CRM software development",
        "min_price": 35000,
        "sections": [
            {"h2": "What a custom ERP covers",
             "lead": "A custom ERP covers only the modules your business actually runs, "
                     "joined to one database so a sale updates stock, billing and reports at once.",
             "bullets": [
                 "Built after learning how your business runs, not from a generic template",
                 "Talks to the ERP and Tally you already use, and fills in their details for you",
                 "Vendor payments and invoices tracked, with due dates and reminders",
                 "Daily action items sent to each person on WhatsApp and email",
                 "Reminders to the team so follow-ups and approvals do not slip",
                 "Orders, stock, purchase and gate entry, production and job cards",
                 "CRM: leads, follow-up dates and conversion by salesperson",
                 "Live insights on your phone, anywhere, any time",
             ]},
            {"h2": "Custom or off-the-shelf: an honest answer",
             "lead": "Buy off-the-shelf if Tally, Zoho or ERPNext already fits 90% of how "
                     "you work; build custom when your process is the advantage and the "
                     "software keeps forcing workarounds.",
             "bullets": [
                 "Off-the-shelf wins on price when your process is standard accounting and stock",
                 "Custom wins when you run job-wise costing, unusual approvals or several entities",
                 "Custom also wins when per-user licence fees grow faster than the business",
                 "We say which one fits at the sizing audit, before any quote",
             ]},
        ],
        "show_sizes": True,
        "not_for": "Wrong for you if Tally or an off-the-shelf ERP already covers your "
                   "process and the team is happy with it. Changing software that works "
                   "costs more than it saves.",
        "faqs": [
            _faq("How much does custom ERP development cost in India?",
                 "With us, custom ERP is priced by size: S from ₹35,000 for one module, "
                 "M from ₹80,000, L from ₹1.3 lakh and XL from ₹3 lakh for multi-department "
                 "systems. The size is set on a free audit and the price is fixed in a "
                 "signed blueprint before coding starts. Hosting is billed to you directly."),
            _faq("How long does it take to build a custom ERP?",
                 "A size-S module takes 20 working days, once the owner has supplied the "
                 "inputs the blueprint lists. Larger systems take longer, and their exact "
                 "delivery date is written into the blueprint the owner signs. You see a "
                 "working demo every week, so progress is visible, not just promised."),
            _faq("Can a custom ERP work with Tally?",
                 "Yes. Most of our ERP builds export invoices, purchases and ledgers to "
                 "Tally, so your accountant keeps working in Tally while operations run "
                 "in the new system. Whether the link is a scheduled export or a live sync "
                 "is decided at sizing, based on your Tally version and volume."),
            _faq("What is T-shirt sizing in software projects?",
                 "T-shirt sizing grades a project S, M, L or XL by counting its steps, "
                 "systems, users and exceptions. We size every process on a free "
                 "45-minute call. The size sets the price band, and the owner signs a "
                 "written scope blueprint before any code is written, which removes "
                 "surprises later."),
            _faq("Who owns the code and the data?",
                 "You do. The source code is committed to your own repository from the "
                 "first day, the database runs on hosting in your name, and you keep every "
                 "credential. If you stop working with us, the software keeps running and "
                 "any developer can maintain it."),
            _faq("Do we have to replace our current ERP or Tally?",
                 "No. Most clients keep Tally or their existing ERP. We build the layer "
                 "around it: it reads and fills in their data, tracks vendor payments and "
                 "invoices, sends each person their daily action items on WhatsApp and "
                 "email, and shows the owner live numbers on a phone, wherever they are."),
        ],
    },

    # ---------------- Service: WhatsApp ERP suite ---------------------------
    "whatsapp-erp-automation-suite": {
        "path": "/services/whatsapp-erp-automation-suite",
        "kind": "service",
        "kicker": "WhatsApp ERP & CRM",
        "title": "WhatsApp ERP, CRM & Business Automation | Agentic AI",
        "description": "WhatsApp-integrated ERP and CRM: automated follow-ups, orders, "
                       "stock alerts and payment reminders on the official WhatsApp "
                       "API. From ₹35,000.",
        "h1": "Run orders, follow-ups and payments from WhatsApp.",
        "answer": "A WhatsApp-integrated ERP connects your business software to the "
                  "official WhatsApp Business API, so orders, follow-ups, stock alerts "
                  "and payment reminders go out automatically from your own number. "
                  "Agentic AI Automation builds these from Faridabad, Delhi NCR. Custom "
                  "builds start at ₹35,000; WhatsApp agents run ₹50,000–₹1.5 lakh.",
        "facts": [
            ("Starting price", "₹35,000 (custom build); WhatsApp AI agents ₹50,000–₹1.5L"),
            ("Channel", "Official WhatsApp Business API on your own number"),
            ("Automates", "Follow-ups, order capture, stock alerts, payment reminders, team updates"),
            ("Connects to", "Your ERP or CRM, Tally, Google Sheets, payment gateways"),
            ("Stack", "WhatsApp Business API, webhooks, n8n, Python, PostgreSQL"),
            ("Messaging cost", "Billed by Meta to you directly, no markup"),
        ],
        "service_type": "WhatsApp Business API integration and ERP automation",
        "min_price": 35000,
        "sections": [
            {"h2": "What the suite automates",
             "lead": "The suite turns the WhatsApp conversations your team already has "
                     "into records in your ERP, and sends the routine messages nobody "
                     "has time to send.",
             "bullets": [
                 "Automated follow-ups on quotes and leads at the dates you set",
                 "Order capture from chat into the ERP, with confirmation sent back",
                 "Low-stock alerts to the purchase team, with the reorder quantity",
                 "Payment reminders with a payment link, stopped when payment arrives",
                 "Daily task and dispatch updates to staff and drivers",
                 "Hand-off to a person, with the full chat, when the bot is unsure",
             ]},
            {"h2": "How it works, technically",
             "lead": "A WhatsApp message reaches our webhook, the workflow reads or writes "
                     "your database, and the reply goes back through the WhatsApp "
                     "Business API, usually within seconds.",
             "bullets": [
                 "Your number is registered on the WhatsApp Business API in your own Meta Business Manager",
                 "Webhooks pass each message to an n8n or Python workflow",
                 "The workflow reads and writes your ERP's PostgreSQL database or API",
                 "Messages outside the 24-hour reply window use Meta-approved templates",
                 "Every message and status change is logged against the customer record",
             ]},
        ],
        "show_sizes": True,
        "not_for": "Wrong for you if you get only a handful of WhatsApp messages a day. "
                   "A person with WhatsApp Business saved replies will be cheaper.",
        "faqs": [
            _faq("How does WhatsApp-integrated ERP automate inventory and payments?",
                 "The ERP watches stock levels and invoice due dates. When stock falls "
                 "below a set level, it messages the purchase team with the reorder "
                 "quantity. When an invoice is due, it sends the customer a reminder with "
                 "a payment link, and it stops reminding as soon as payment is recorded."),
            _faq("Do I need the WhatsApp Business API or the normal app?",
                 "Automation needs the WhatsApp Business API. The normal WhatsApp Business "
                 "app allows saved replies but no reliable integration with an ERP. We set "
                 "up the API on your own number inside your Meta Business Manager, so the "
                 "number and its history stay yours."),
            _faq("What does WhatsApp automation cost per month?",
                 "Two parts. Meta charges per conversation or message by category, billed "
                 "to your card directly. Hosting costs depend on volume and run on your "
                 "account. We add no markup to either. Our build fee is one-time, and "
                 "monthly support is optional."),
            _faq("Can it send bulk promotional messages?",
                 "Only to customers who opted in, using Meta-approved marketing templates. "
                 "We do not build spam blasts to bought lists: they get numbers blocked "
                 "and breach Meta's policy. The suite is built for transactional messages "
                 "and follow-ups with people who already know you."),
            _faq("Will it work with my existing CRM or Tally?",
                 "Usually yes. If your CRM or ERP has an API, the workflow writes to it "
                 "directly. Tally connects through exports or its XML interface. If you "
                 "have no system yet, we build the ERP or CRM core first, from ₹35,000, "
                 "and connect WhatsApp to it."),
        ],
    },

    # ---------------- Service: AI agents / RPA ------------------------------
    "ai-agents-rpa-automation": {
        "path": "/services/ai-agents-rpa-automation",
        "kind": "service",
        "kicker": "AI agents, RPA & workflows",
        "title": "AI Agent Development, RPA & n8n Automation | Delhi NCR",
        "description": "Custom AI agents (LangGraph, RAG), n8n workflows and UiPath RPA "
                       "for back-office work. Published prices from ₹40,000. Faridabad, "
                       "Delhi NCR; 9 years of RPA delivery.",
        "h1": "AI agents, RPA and workflows, matched to the job.",
        "answer": "Agentic AI Automation builds custom AI agents with LangGraph and RAG, "
                  "n8n workflows and UiPath RPA bots for back-office work. Published prices "
                  "are ₹40,000–₹2 lakh for n8n workflows, ₹1.5–5 lakh for AI agents and "
                  "₹1–6 lakh for RPA. The team is in Faridabad, Delhi NCR, with nine years "
                  "of RPA delivery.",
        "facts": [
            ("n8n workflows", "₹40,000 – ₹2L, 1–3 weeks"),
            ("AI agents", "₹1.5L – ₹5L, 4–6 weeks"),
            ("UiPath & RPA", "₹1L – ₹6L, 3–8 weeks"),
            ("RPA to AI migration", "Quoted after audit, 6–12 weeks"),
            ("Stack", "LangGraph, Python, .NET, PostgreSQL, vector databases, RAG, n8n, UiPath"),
            ("Experience", "9 years of enterprise RPA; UiPath certified"),
        ],
        "service_type": "AI agent development and robotic process automation",
        "min_price": 40000,
        "sections": [
            {"h2": "Which tool for which job",
             "lead": "Use n8n when the systems have APIs, a Python or LangGraph agent when "
                     "the work needs judgement over documents or text, and RPA only when "
                     "a system has no API at all.",
             "bullets": [
                 "n8n: moving data between apps with APIs; cheapest and quickest to change",
                 "LangGraph agents: multi-step reasoning, reading documents, deciding a next step",
                 "RAG: answering from your own documents, with sources, instead of guessing",
                 "UiPath RPA: legacy desktop software and portals with no API",
                 "Most real builds combine two of these; the sizing audit decides which",
             ]},
            {"h2": "Guardrails we build into every agent",
             "lead": "Every agent we ship has a confidence threshold, a human review queue "
                     "below it, and a log of every decision it made.",
             "bullets": [
                 "Confidence thresholds, with low-confidence cases sent to a person",
                 "Audit log of every input, decision and output",
                 "An evaluation set you keep, to test any later change",
                 "Model API keys on your account, so usage is billed to you at cost",
             ]},
        ],
        "show_sizes": False,
        "not_for": "Wrong for you if the process changes every month. Automate a process "
                   "once it is stable; until then, a checklist is the right tool.",
        "faqs": [
            _faq("n8n vs custom Python or LangGraph agents: which should I use?",
                 "Use n8n when the job is moving data between apps that have APIs; it is "
                 "cheaper and easier to change. Use Python or LangGraph agents when the "
                 "work needs judgement, such as reading documents or choosing a next step. "
                 "Many builds use both: n8n for plumbing, an agent for decisions."),
            _faq("How much does AI agent development cost in India?",
                 "Our published range is ₹1.5 lakh to ₹5 lakh for a custom AI agent, "
                 "delivered in four to six weeks. Simpler n8n workflows start at ₹40,000. "
                 "The model's usage cost is billed to your own account by the provider, at "
                 "cost, so the price does not grow with a hidden markup."),
            _faq("Is RPA still worth it now that AI agents exist?",
                 "Yes, for one case: software with no API, such as older desktop "
                 "applications and government portals. There, RPA is still the reliable "
                 "option. Where an API exists, an API workflow or AI agent is cheaper to "
                 "run and breaks less often when screens change."),
            _faq("What is RAG and when does a business need it?",
                 "RAG, retrieval-augmented generation, lets an AI answer from your own "
                 "documents, such as price lists, SOPs or contracts, and cite where the "
                 "answer came from. A business needs it when staff or customers keep "
                 "asking questions whose answers already exist somewhere in your files."),
            _faq("What happens when an AI agent makes a mistake?",
                 "Each agent has a confidence threshold. Below it, the case goes to a "
                 "person's review queue instead of being acted on. Every decision is "
                 "logged, so a mistake can be traced and fixed, and after handover we fix "
                 "defects free for 30 days."),
        ],
    },

    # ---------------- Geo: Delhi NCR hub ------------------------------------
    "delhi-ncr": {
        "path": "/delhi-ncr",
        "kind": "geo",
        "city": "Delhi NCR",
        "geo_type": "AdministrativeArea",
        "kicker": "Delhi NCR",
        "title": "AI Automation Company in Delhi NCR | Custom ERP from ₹35k",
        "description": "AI automation, custom ERP/CRM and WhatsApp automation for Delhi "
                       "NCR, from a team in Faridabad. Prices published from ₹35,000; "
                       "code in your repo.",
        "h1": "An automation company that is actually in Delhi NCR.",
        "answer": "Agentic AI Automation is an AI automation and custom software company "
                  "based in Faridabad, Haryana, serving businesses across Delhi, Gurugram, "
                  "Noida and Faridabad. It builds custom ERP and CRM from ₹35,000, WhatsApp "
                  "automation and AI agents, with published prices, a signed scope before "
                  "coding, and code delivered to the client.",
        "facts": [
            ("Based in", "Faridabad, Haryana, inside Delhi NCR"),
            ("Serves", "Delhi, Gurugram, Noida, Faridabad, Ghaziabad and Greater Noida"),
            ("Starting price", "₹35,000 for custom software; all prices published"),
            ("Businesses served", "20+"),
            ("Experience", "11 years in enterprise IT, 9 in RPA and automation"),
            ("Hours", "Mon–Sat, 10:00–19:00 IST"),
        ],
        "sections": [
            {"h2": "Where Delhi NCR businesses usually start",
             "lead": "The first project is almost always the job that is done by hand most "
                     "often, and it differs by what the business does.",
             "bullets": [
                 "Manufacturers (Okhla, Naraina, Wazirpur, Bawana): gate entry, job cards, stock",
                 "Traders and distributors (Chandni Chowk, Karol Bagh, Sadar): orders and payment follow-ups on WhatsApp",
                 "Clinics and diagnostic centres: WhatsApp booking and reminders",
                 "CA and CS firms: client document collection and compliance reminders",
                 "Offices in Connaught Place, Nehru Place and Gurugram: invoice and document processing",
             ]},
        ],
        "checklist": True,
        "children": [
            {"label": "Faridabad", "url": "/faridabad", "text": "Our home base. Engineering, auto-component and crane manufacturing."},
            {"label": "Gurugram", "url": "/gurgaon", "text": "Udyog Vihar and Manesar suppliers, corporate back offices, real estate."},
            {"label": "Noida", "url": "/noida", "text": "Electronics and apparel exporters, IT services, coaching institutes."},
        ],
        "faqs": [
            _faq("Which is the best AI automation company in Delhi NCR?",
                 "The best one for you shows its prices, has a real NCR address, puts the "
                 "scope in writing before work starts and gives you the code. Agentic AI "
                 "Automation, in Faridabad, publishes prices from ₹35,000 and does all four. "
                 "Run the same checks on anyone you shortlist, us included."),
            _faq("How much does AI automation cost in Delhi?",
                 "Our published prices: custom ERP or CRM from ₹35,000, n8n workflows "
                 "₹40,000–₹2 lakh, WhatsApp AI agents ₹50,000–₹1.5 lakh, custom AI agents "
                 "₹1.5–5 lakh and RPA ₹1–6 lakh. Delhi clients pay the same as everyone "
                 "else, and the exact price is fixed in a signed blueprint."),
            _faq("Is Agentic AI Automation based in Delhi?",
                 "We are based in Faridabad, Haryana, which is part of Delhi NCR. We do not "
                 "have a separate office in Delhi and will not claim one. Clients across "
                 "Delhi, Gurugram and Noida work with us over calls, WhatsApp and in-person "
                 "meetings when a site visit helps the scoping."),
            _faq("Do you meet clients in person in Delhi NCR?",
                 "Yes, when it helps. Seeing a shop floor or a godown for an hour often "
                 "saves a week of guesswork in an ERP build, so we visit for scoping where "
                 "the process is physical. Routine weekly demos run online, which keeps the "
                 "project moving and the cost down."),
        ],
    },

    # ---------------- Geo: Faridabad ----------------------------------------
    "faridabad": {
        "path": "/faridabad",
        "kind": "geo",
        "city": "Faridabad",
        "geo_type": "City",
        "kicker": "Faridabad",
        "title": "AI Automation & Custom ERP in Faridabad | Agentic AI",
        "description": "Faridabad-based team building custom ERP, WhatsApp automation and "
                       "AI agents for local manufacturers and traders. From ₹35,000, "
                       "scope signed before coding.",
        "h1": "Custom ERP and automation, built in Faridabad for Faridabad.",
        "answer": "Agentic AI Automation is a Faridabad-based company that builds custom "
                  "ERP, CRM, WhatsApp automation and AI agents for manufacturers, traders "
                  "and service firms across Faridabad's industrial sectors. Builds start at "
                  "₹35,000, the owner signs the scope before coding, and the code is "
                  "delivered to the client.",
        "facts": [
            ("Office", "Faridabad, Haryana"),
            ("Industrial areas served", "Sectors 24, 25, 58 and 59, IMT Faridabad, Mathura Road, NIT"),
            ("Typical clients", "Engineering, fabrication, auto-component and crane manufacturers; traders"),
            ("Starting price", "₹35,000"),
            ("Site visits", "Same-day, anywhere in Faridabad"),
        ],
        "sections": [
            {"h2": "Built for how Faridabad factories work",
             "lead": "Most Faridabad manufacturers run on registers, Excel and Tally, and "
                     "lose time where those three meet: the gate, the job card and the invoice.",
             "bullets": [
                 "Gate entry and purchase orders matched to material received",
                 "Job cards and production status by order, visible to the owner on a phone",
                 "Dispatch and challan tracking, linked to billing",
                 "Tally export, so accounts keep working the way they do now",
                 "Our current flagship build is an ERP for a Faridabad crane manufacturer",
             ]},
        ],
        "faqs": [
            _faq("Is there an ERP developer in Faridabad?",
                 "Yes. Agentic AI Automation builds custom ERP in Faridabad, starting at "
                 "₹35,000, and is currently building an ERP for a local crane manufacturer. "
                 "Because the team is in Faridabad, the sizing visit to your factory or "
                 "godown is a same-day trip, and weekly demos can be in person."),
            _faq("What does a Faridabad manufacturer automate first?",
                 "Usually gate entry and purchase orders, because that is where material, "
                 "paperwork and Tally drift apart. Next come job cards, so the owner can see "
                 "production status by order, and then dispatch and billing. We size each "
                 "step on a free audit and start with the one costing most hours."),
            _faq("Can you work with our existing Tally setup?",
                 "Yes. The new system handles operations and exports invoices, purchases "
                 "and ledgers to Tally, so your accountant does not change how they work. "
                 "Whether it is a scheduled export or a live sync is decided at sizing, "
                 "based on your Tally version and how many vouchers you post."),
        ],
    },

    # ---------------- Geo: Gurugram -----------------------------------------
    "gurgaon": {
        "path": "/gurgaon",
        "kind": "geo",
        "city": "Gurugram",
        "geo_type": "City",
        "kicker": "Gurugram (Gurgaon)",
        "title": "AI Automation Company in Gurugram (Gurgaon) | Agentic AI",
        "description": "AI agents, RPA, WhatsApp automation and custom ERP for Gurugram "
                       "suppliers, back offices and real-estate teams. Published prices "
                       "from ₹35,000; team in Delhi NCR.",
        "h1": "Automation for Gurugram's suppliers, back offices and sales teams.",
        "answer": "Agentic AI Automation builds AI agents, RPA, WhatsApp automation and "
                  "custom ERP for Gurugram businesses, from auto-component suppliers in "
                  "Udyog Vihar and IMT Manesar to corporate back offices and real-estate "
                  "sales teams. The team is in Faridabad, Delhi NCR; prices are published "
                  "and start at ₹35,000.",
        "facts": [
            ("Areas served", "Udyog Vihar, IMT Manesar, Sector 18, Sector 37, Sohna Road, Golf Course Road"),
            ("Typical work", "Supplier POs and dispatch, back-office document processing, lead qualification"),
            ("Starting price", "₹35,000"),
            ("Team location", "Faridabad, Delhi NCR"),
        ],
        "sections": [
            {"h2": "Where Gurugram businesses usually start",
             "lead": "Gurugram's mix is unusual: factory suppliers, large back offices and "
                     "sales-led businesses, and each has a different first process to automate.",
             "bullets": [
                 "Auto-component suppliers: PO, schedule and dispatch tracking against customer portals",
                 "Back offices and shared services: invoice, claim and KYC processing with a review queue",
                 "Real estate and brokers: WhatsApp lead qualification and site-visit booking",
                 "Portals with no API: RPA bots, with nine years of UiPath delivery behind them",
             ]},
        ],
        "faqs": [
            _faq("Do you have an office in Gurugram?",
                 "No. Our team is in Faridabad, which is part of Delhi NCR, and we work "
                 "with Gurugram clients over calls, WhatsApp and site visits during scoping. "
                 "We would rather say that plainly than list an address we do not have, "
                 "which several Gurugram pages online do."),
            _faq("Can you automate uploads to customer supplier portals?",
                 "Often, yes. If the portal offers an API we use it; if not, an RPA bot "
                 "logs in and uploads schedules, invoices or dispatch details the way a "
                 "person would, with logs and alerts when the portal changes. Portal terms "
                 "are checked at sizing before anything is built."),
            _faq("How do real-estate teams use WhatsApp automation?",
                 "The agent replies to every portal and ad enquiry within seconds, asks "
                 "budget, location and timeline, and books site visits into the sales "
                 "calendar. Serious buyers reach a salesperson with the full chat; the "
                 "rest get follow-ups on a schedule, so no lead is left unanswered."),
        ],
    },

    # ---------------- Geo: Noida --------------------------------------------
    "noida": {
        "path": "/noida",
        "kind": "geo",
        "city": "Noida",
        "geo_type": "City",
        "kicker": "Noida",
        "title": "AI Automation & Custom Software in Noida | Agentic AI",
        "description": "Custom ERP, WhatsApp automation and AI agents for Noida and Greater "
                       "Noida exporters, manufacturers and coaching institutes. From "
                       "₹35,000, published prices.",
        "h1": "Automation for Noida's exporters, factories and institutes.",
        "answer": "Agentic AI Automation builds custom ERP, WhatsApp automation and AI "
                  "agents for businesses in Noida and Greater Noida, including electronics "
                  "and apparel manufacturers, exporters and coaching institutes. The team is "
                  "in Faridabad, Delhi NCR. Prices are published and custom builds start at "
                  "₹35,000.",
        "facts": [
            ("Areas served", "Phase 1 and 2, Sectors 57, 58, 62 and 63, Greater Noida, Ecotech"),
            ("Typical work", "Order and inventory systems, export documents, enquiry handling"),
            ("Starting price", "₹35,000"),
            ("Team location", "Faridabad, Delhi NCR"),
        ],
        "sections": [
            {"h2": "Where Noida businesses usually start",
             "lead": "Noida's first automation is usually either paperwork that repeats for "
                     "every order, or enquiries that arrive faster than staff can answer.",
             "bullets": [
                 "Apparel and electronics exporters: order, packing list and invoice documents generated together",
                 "Manufacturers: inventory and production tracking by order and line",
                 "Coaching institutes: WhatsApp enquiry replies, demo-class booking and fee reminders",
                 "IT and services firms: invoice processing and timesheet-to-billing workflows",
             ]},
        ],
        "faqs": [
            _faq("Do you work with businesses in Greater Noida?",
                 "Yes. We serve Noida and Greater Noida, including the Ecotech industrial "
                 "areas, from our base in Faridabad. Scoping visits are arranged when the "
                 "process is physical, such as a production line or warehouse, and the "
                 "weekly build demos run online."),
            _faq("Can you automate export documentation?",
                 "Yes, for the documents that repeat for every order: invoices, packing "
                 "lists and shipping instructions generated from one order record, so a "
                 "change is made once. Filings on government portals are handled with RPA "
                 "where the portal has no API, with a person approving before submission."),
            _faq("How do coaching institutes use WhatsApp automation?",
                 "The agent answers course, batch and fee questions instantly, books demo "
                 "classes and sends fee-due reminders with a payment link. Counsellors get "
                 "the students who are ready to enrol, with the full chat, instead of "
                 "answering the same five questions all day."),
        ],
    },
}


def page(slug):
    return PAGES.get(slug)


# ---------------------------------------------------------------------------
# JSON-LD
# ---------------------------------------------------------------------------
def schema_graph(slug):
    """One @graph per page. The Organization node itself ships from
    templates/schema/organization.html; nodes here reference it by @id."""
    p = PAGES[slug]
    url = SITE_URL + p["path"]
    crumbs = [{"name": "Home", "url": SITE_URL + "/"}]
    if p["kind"] == "service":
        crumbs.append({"name": "Services", "url": SITE_URL + "/services"})
    elif slug != "delhi-ncr":
        crumbs.append({"name": "Delhi NCR", "url": SITE_URL + "/delhi-ncr"})
    crumbs.append({"name": p["kicker"]})

    graph = [
        {
            "@type": "WebPage",
            "@id": url + "#webpage",
            "url": url,
            "name": p["title"],
            "description": p["description"],
            "inLanguage": "en-IN",
            "isPartOf": {"@id": SITE_URL + "/#website"},
            "about": {"@id": url + "#service"},
            # Points answer engines at the answer-first block and the FAQ.
            "speakable": {"@type": "SpeakableSpecification",
                          "cssSelector": [".answer", ".faq summary"]},
        },
        {
            "@type": "BreadcrumbList",
            "itemListElement": [
                dict({"@type": "ListItem", "position": i + 1, "name": c["name"]},
                     **({"item": c["url"]} if "url" in c else {}))
                for i, c in enumerate(crumbs)
            ],
        },
        {
            "@type": "FAQPage",
            "mainEntity": [
                {"@type": "Question", "name": f["q"],
                 "acceptedAnswer": {"@type": "Answer", "text": f["a"]}}
                for f in p["faqs"]
            ],
        },
    ]

    if p["kind"] == "service":
        node = {
            "@type": "Service",
            "@id": url + "#service",
            "name": p["kicker"],
            "serviceType": p["service_type"],
            "description": p["answer"],
            "url": url,
            "provider": {"@id": ORG_ID},
            "areaServed": [
                {"@type": "AdministrativeArea", "name": "Delhi NCR"},
                {"@type": "Country", "name": "India"},
            ],
            "offers": {
                "@type": "Offer",
                "url": url,
                "priceCurrency": "INR",
                "availability": "https://schema.org/InStock",
                "priceSpecification": {
                    "@type": "PriceSpecification",
                    "minPrice": p["min_price"],
                    "priceCurrency": "INR",
                },
            },
        }
        graph.append(node)
    else:
        graph.append({
            "@type": "ProfessionalService",
            "@id": url + "#service",
            "name": f"Agentic AI Automation — {p['city']}",
            "url": url,
            "description": p["answer"],
            "parentOrganization": {"@id": ORG_ID},
            "email": "Contact@agenticAiAutomation.co",
            "telephone": "+917982881739",
            "priceRange": "₹35,000+",
            "currenciesAccepted": "INR",
            "address": {"@type": "PostalAddress", "addressLocality": "Faridabad",
                        "addressRegion": "Haryana", "addressCountry": "IN"},
            "areaServed": {"@type": p["geo_type"], "name": p["city"]},
            "openingHoursSpecification": [{
                "@type": "OpeningHoursSpecification",
                "dayOfWeek": ["Monday", "Tuesday", "Wednesday", "Thursday",
                              "Friday", "Saturday"],
                "opens": "10:00", "closes": "19:00"}],
            "knowsAbout": FACTS["stack"],
        })

    graph.append({
        "@type": "Person",
        "@id": SITE_URL + "/#founder",
        "name": FOUNDER["name"],
        "jobTitle": FOUNDER["job_title"],
        "description": FOUNDER["about"],
        "worksFor": {"@id": ORG_ID},
        **({"sameAs": FOUNDER["same_as"]} if FOUNDER["same_as"] else {}),
    })

    # Reviews: only real, signed, named ones; attached to the service they
    # are about. No AggregateRating - Google shows no stars for self-hosted
    # reviews of your own business, and an unsourced rating is a liability.
    for r in REVIEWS:
        if r.get("service") == slug:
            graph.append({
                "@type": "Review",
                "itemReviewed": {"@id": url + "#service"},
                "author": {"@type": "Person", "name": r["author"]},
                "reviewBody": r["text"],
                "datePublished": r["date"],
                "publisher": {"@id": ORG_ID},
            })

    return json.dumps({"@context": "https://schema.org", "@graph": graph},
                      ensure_ascii=False, indent=2)
