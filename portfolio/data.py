"""Structured portfolio content and metadata in pure Python."""

NAV_ITEMS: list[dict[str, str]] = [
    {"label": "Home", "href": "#home"},
    {"label": "Experience", "href": "#experience"},
    {"label": "Extracurricular", "href": "#extracurricular"},
    {"label": "Education", "href": "#education"},
    {"label": "Projects", "href": "#projects"},
    {"label": "Skills", "href": "#skills"},
    {"label": "Beyond Work", "href": "#hobbies"},
    {"label": "About", "href": "#about"},
]

ROTATING_PHRASES: list[str] = [
    "vision AI models",
    "full-stack web apps",
    "smart IoT systems",
    "ML data pipelines",
    "AI-powered tools",
]

PROFILE = {
    "full_name": "Md. Ahnaf Iqbal",
    "short_name": "Ahnaf",
    "monogram": "AI",
    "page_title": "Ahnaf Iqbal | Portfolio",
    "page_description": (
        "BRAC University CSE graduate (Highest Distinction) and ex-ULIP R&D "
        "intern at Unilever building AI, software, and connected hardware."
    ),
    "location": "Dhaka, Bangladesh",
    "kicker": "DHAKA, BANGLADESH · OPEN TO AI, DATA & R&D ROLES",
    "bio": (
        "Focused on turning technical innovation into commercial value. As a BRAC "
        "University CSE graduate (Highest Distinction) and former R&D intern at "
        "Unilever, I build integrated software, intelligent systems, and connected "
        "hardware around real business needs to automate bottlenecks and optimize "
        "operational workflows."
    ),
    "email": "ahnafiqbal15@gmail.com",
    "github_url": "https://github.com/ahnaf-iqbal",
    "linkedin_url": "https://www.linkedin.com/in/ahnaf-iqbal-anq/",
    "card_filename": "ahnaf_iqbal.py",
    "card_status": "Available",
    "focus_items": [
        {"label": "Focus", "value": "Machine Learning & Computer Vision"},
        {"label": "Recent", "value": "Unilever R&D · BRAC University"},
        {"label": "Education", "value": "B.Sc. CSE, BRAC University"},
    ],
    "domain_pills": ["AI / ML", "COMPUTER VISION", "R&D", "IOT & ROBOTICS"],
    "hero_stats": [
        {
            "label": "STUDENTS TUTORED",
            "short_label": "Students Tutored",
            "value": "500+",
            "accent_suffix": "",
            "highlighted": False,
            "description": (
                "Supported as an Undergraduate Teaching Assistant across three terms, "
                "mentoring students in Digital Logic Design through structured lab "
                "guidance and academic coursework."
            ),
        },
        {
            "label": "R&D COST REDUCTION",
            "short_label": "R&D Cost Cut",
            "value": "65%",
            "accent_suffix": "",
            "highlighted": False,
            "description": (
                "Cut laboratory equipment costs during Unilever R&D internship by "
                "scoping and locally assembling a custom fragrance testing apparatus, "
                "eliminating import lead times."
            ),
        },
        {
            "label": "CERTIFICATIONS",
            "short_label": "Certifications",
            "value": "23",
            "accent_suffix": "",
            "highlighted": False,
            "description": (
                "Documented growth across verified certificates covering technical "
                "AI & engineering courses, corporate readiness workshops, "
                "leadership, and competitive recognitions."
            ),
        },
    ],
}

ABOUT = {
    "kicker": "07 · ABOUT",
    "title": "An engineer who turns complex problems into structured, practical systems.",
    "subtitle": (
        "The common thread across my work is first-principles execution: break down "
        "ambiguous technical or operational problems, verify what works, and build "
        "solutions that hold up in practice."
    ),
    "portrait": "/photos/about_portrait.jpg?v=1",
    "cards": [
        {
            "heading": "What I care about",
            "paragraphs": [
                (
                    "I work best where engineering, research, and collaborative "
                    "problem-solving reinforce each other. That is why full-stack "
                    "development, AI systems, and applied R&D feel like parts of one "
                    "cohesive craft rather than separate tracks."
                ),
                (
                    "I am especially drawn to uncovering optimization scope within "
                    "complex systems, building applied AI and software solutions that "
                    "cut operational cost and save time without compromising accuracy, "
                    "structure, or reliability."
                ),
            ],
        },
        {
            "heading": "Current direction",
            "paragraphs": [
                (
                    "Right now, I am focused on early-career roles in AI/ML, software "
                    "engineering, and technical R&D where analytical rigor and fast "
                    "execution matter, while building practical web and AI systems "
                    "engineered to deliver measurable efficiency outside the lab."
                ),
            ],
        },
    ],
}

# Swap or tune each photo's framing (`object_position`, `scale`, `transform_origin`) anytime!
ABOUT_PHOTOS: list[dict[str, str]] = [
    {
        "index": "01",
        "src": "/photos/photo_1.jpg",
        "object_position": "55% 22%",
        "scale": "1.14",
        "transform_origin": "62% 28%",
        "title": "Leadership & Corporate",
        "caption": "BRACU CSE · Unilever R&D",
    },
    {
        "index": "02",
        "src": "/photos/photo_2.jpg",
        "object_position": "52% 88%",
        "scale": "1.22",
        "transform_origin": "55% 60%",
        "title": "Convocation Day",
        "caption": "B.Sc. CSE · Highest Distinction",
    },
    {
        "index": "03",
        "src": "/photos/photo_3.jpg",
        "object_position": "50% 18%",
        "scale": "1.05",
        "transform_origin": "50% 28%",
        "title": "Dhaka, Bangladesh",
        "caption": "Builder, Researcher & Mentor",
    },
    {
        "index": "04",
        "src": "/photos/photo_4.jpg",
        "object_position": "48% 58%",
        "scale": "1.34",
        "transform_origin": "46% 62%",
        "title": "Off the Clock",
        "caption": "Ideas, coffee & conversations",
    },
    {
        "index": "05",
        "src": "/photos/photo_5.jpg",
        "object_position": "22% 35%",
        "scale": "1.26",
        "transform_origin": "20% 38%",
        "title": "Art & Visual Craft",
        "caption": "Photography & creative direction",
    },
    {
        "index": "06",
        "src": "/photos/photo_6.jpg",
        "object_position": "52% 45%",
        "scale": "1.38",
        "transform_origin": "52% 48%",
        "title": "Formal & Events",
        "caption": "Presenting, hosting & connecting",
    },
    {
        "index": "07",
        "src": "/photos/photo_7.jpg",
        "object_position": "54% 62%",
        "scale": "1.65",
        "transform_origin": "55% 60%",
        "title": "Evening Lights",
        "caption": "Dhaka skyline & rooftop moments",
    },
    {
        "index": "08",
        "src": "/photos/photo_8.jpg",
        "object_position": "14% 48%",
        "scale": "1.0",
        "transform_origin": "30% 48%",
        "title": "Unilever Bangladesh",
        "caption": "ULIP R&D Internship · Dhaka",
    },
]

MOBILE_PROJECT_FILTERS: list[dict[str, str]] = [
    {"id": "all", "label": "All (11)"},
    {"id": "ai", "label": "AI & Vision"},
    {"id": "rd", "label": "Unilever R&D"},
    {"id": "robotics", "label": "IoT & Hardware"},
    {"id": "fullstack", "label": "Full-Stack / 3D"},
]

MOBILE_DRAWER_SECTIONS: list[dict[str, str]] = [
    {"num": "01", "label": "Experience", "href": "#experience"},
    {"num": "02", "label": "Extracurricular", "href": "#extracurricular"},
    {"num": "03", "label": "Education", "href": "#education"},
    {"num": "04", "label": "Selected Work", "href": "#projects"},
    {"num": "05", "label": "Skills & Certs", "href": "#skills"},
    {"num": "06", "label": "Beyond Work", "href": "#hobbies"},
    {"num": "07", "label": "About", "href": "#about"},
    {"num": "08", "label": "Contact", "href": "#contact"},
]

PROJECTS: list[dict] = [
    {
        "id": "wasterefine",
        "index": "01",
        "short_label": "WasteRefine",
        "accent_hex": "#14B8A6",
        "title": "WasteRefine",
        "tagline": "Teaching cameras to spot and separate cluttered recyclable waste.",
        "stage_badge": "DINOv2 · 2,213 Labeled Images",
        "thumbnail": "/projects/wasterefine.jpg",
        "category": "ai",
        "category_label": "AI & Computer Vision",
        "dates": "Sep 2025 – Apr 2026",
        "summary": (
            "Visual AI research designed to help recycling facilities accurately pick out "
            "plastic, metal, and paper from messy, overlapping waste piles—making automated "
            "sorting faster and cleaner."
        ),
        "highlights": [
            "Helps automated recycling centers spot and separate rigid plastic, soft plastic, metal, and paper even in messy, overlapping piles",
            "Built from 2,213 real-world waste photos collected across streets and dumpyards in Bangladesh",
            "Traces sharper outlines around tangled items while staying lightweight enough for practical sorting",
        ],
        "role": "Lead Researcher & Model Architect (BRAC University)",
        "outcome": (
            "Built a 2,213-image Bangladesh benchmark dataset; outperformed baselines "
            "across WasteRefine, ZeroWaste-F, and SpectralWaste with fewer parameters."
        ),
        "tags": ["PyTorch", "DINOv2", "Computer Vision", "Semantic Segmentation"],
        "github_url": "https://github.com/ahnaf-iqbal/WasteRefine",
        "icon": "layers",
    },
    {
        "id": "stockwatch",
        "index": "02",
        "short_label": "StockWatch",
        "accent_hex": "#38BDF8",
        "title": "StockWatch",
        "tagline": "Turning real-time market tracking into clear daily AI briefings.",
        "stage_badge": "AI Market Digest · Daily Alert Mail Sent",
        "thumbnail": "/projects/stockwatch.jpg",
        "category": "ai",
        "category_label": "AI & Full-Stack",
        "dates": "Oct 2025 – Dec 2025",
        "summary": (
            "An investor watchlist web app that tracks live stock prices, turns long "
            "financial news into quick daily summaries, and automatically emails "
            "personalized market alerts."
        ),
        "highlights": [
            "Lets investors track live stock prices and manage personal watchlists in one clean dashboard",
            "Turns long, noisy financial news articles into short, easy-to-read daily market briefings",
            "Automatically emails scheduled daily alerts so users never miss key price or news shifts",
        ],
        "role": "Full-Stack & AI Pipeline Developer",
        "outcome": (
            "Automated market news synthesis and scheduled email digests for "
            "personalized investor watchlists."
        ),
        "tags": ["Next.js", "MongoDB", "Finnhub API", "AI Summarization"],
        "github_url": "https://github.com/ahnaf-iqbal/stockwatch_beta",
        "live_url": "https://stockwatch-olive.vercel.app",
        "icon": "bar-chart-3",
    },
    {
        "id": "student-performance",
        "index": "03",
        "short_label": "Student Analysis",
        "accent_hex": "#818CF8",
        "title": "Student Performance",
        "tagline": "Uncovering what truly drives grades across 8,599 students.",
        "stage_badge": "K-Means · Random Forest · 8.6K Rows",
        "thumbnail": "/projects/student_fig_3.png",
        "category": "ai",
        "category_label": "Data Science & ML",
        "dates": "Nov 2025 – Dec 2025",
        "summary": (
            "A data study of 8,599 secondary school students in Bangladesh showing how "
            "family background and school environment shape exam results—and helping "
            "spot at-risk students early."
        ),
        "highlights": [
            "Analyzed records of 8,599 secondary school students in Bangladesh to uncover why grades vary widely",
            "Spots students at risk of falling behind early so educators can intervene before exams",
            "Reveals how parents' education, school location, and family size shape academic outcomes",
        ],
        "role": "Data Scientist & ML Researcher",
        "outcome": (
            "Identified distinct performance strata via unsupervised clustering and "
            "predicted outcomes using Random Forest classification."
        ),
        "tags": ["Python", "Scikit-Learn", "Random Forest", "K-Means"],
        "github_url": "https://github.com/ahnaf-iqbal/student-performance-analysis-socioeconomic-factors",
        "icon": "sparkles",
    },
    {
        "id": "smart-car-rental",
        "index": "04",
        "short_label": "Smart Car IoT",
        "accent_hex": "#F59E0B",
        "title": "Smart Car Rental",
        "tagline": "Contactless tap-card gate access, live billing, and remote lot monitoring.",
        "stage_badge": "Multi-MCU · RFID · GPS Telemetry",
        "thumbnail": "/projects/smart_car_rental.jpg",
        "category": "robotics",
        "category_label": "Robotics & IoT",
        "dates": "Jul 2025 – Aug 2025",
        "summary": (
            "An automated car rental lot prototype that handles contactless card check-in, "
            "calculates live rental fees, blocks unauthorized entry with instant alerts, "
            "and streams live location and camera feeds."
        ),
        "highlights": [
            "Automates contactless vehicle pickup and return with instant tap-card gate access and auto-billing",
            "Triggers an instant red security alert and blocks the barrier if an unauthorized card tries to enter",
            "Streams live vehicle location and security camera footage so operators can monitor lots remotely",
        ],
        "role": "Embedded Systems & IoT Engineer (CSE461)",
        "outcome": (
            "Isolated motor current and eliminated SPI bus conflicts across dual "
            "Arduino Uno R3 and ESP32 modules with real-time Wi-Fi telemetry."
        ),
        "tags": ["Arduino", "ESP32-CAM", "RFID", "GPS Telemetry"],
        "github_url": "https://github.com/ahnaf-iqbal/Smart-Car-Rental-System",
        "icon": "cpu",
    },
    {
        "id": "highway-surfer",
        "index": "05",
        "short_label": "Highway Surfer",
        "accent_hex": "#A855F7",
        "title": "Highway Surfer",
        "tagline": "A 3D endless-runner driving game built completely from scratch.",
        "stage_badge": "PyOpenGL · Custom 3D Pipeline",
        "thumbnail": "/projects/highway_surfer.jpg",
        "category": "software",
        "category_label": "3D Graphics & Python",
        "dates": "Apr 2025 – May 2025",
        "summary": (
            "A fast-paced 3D driving game created from the ground up—featuring dynamic "
            "lighting, smooth lane steering, oncoming road barriers, and live score "
            "tracking without using a pre-built game engine."
        ),
        "highlights": [
            "Delivers a smooth 3D endless-runner driving experience with responsive lane switching and dynamic lighting",
            "Continuously generates oncoming road barriers and gradually raises speed to keep gameplay challenging",
            "Tracks live distance, score, and instant crash detection without relying on any pre-built game engine",
        ],
        "role": "Graphics & Gameplay Developer",
        "outcome": (
            "Implemented procedural obstacle spawning, progressive speed scaling, "
            "and bounding-box collision detection without a game engine."
        ),
        "tags": ["Python", "PyOpenGL", "3D Rendering", "Game Physics"],
        "github_url": "https://github.com/ahnaf-iqbal/highway_surfer",
        "icon": "code",
    },
    {
        "id": "obstacle-robot",
        "index": "06",
        "short_label": "Obstacle Robot",
        "accent_hex": "#10B981",
        "title": "Obstacle Robot",
        "tagline": "A self-steering robot that dodges obstacles with zero computer code.",
        "stage_badge": "TTL 7404 · Sub-20ns Gate Logic",
        "thumbnail": "/projects/obstacle_robot.jpg",
        "category": "robotics",
        "category_label": "Digital Logic & Robotics",
        "dates": "Apr 2023 – May 2023",
        "summary": (
            "A self-navigating mobile robot built purely from basic electronic switches "
            "instead of a programmable computer—reacting instantly to avoid barriers, "
            "backed by a visual path simulator."
        ),
        "highlights": [
            "Navigates around physical barriers completely on its own—without needing any programmable computer or code",
            "Reacts almost instantaneously to blocked paths by automatically choosing the clearest turn direction",
            "Includes a visual 2D path simulator to preview and verify how the robot clears tight courses beforehand",
        ],
        "role": "Digital Logic & Hardware Designer (CSE260)",
        "outcome": (
            "Achieved sub-20ns gate-level steering decisions alongside Verilog "
            "testbenches and a 2D Python kinematic simulator."
        ),
        "tags": ["Verilog HDL", "TTL 7404", "Python Simulator", "L298N"],
        "github_url": "https://github.com/ahnaf-iqbal/Autonomous-Obstacle-Avoiding-Robot",
        "icon": "bot",
    },
    {
        "id": "unilever-genai-packaging",
        "index": "07",
        "short_label": "GenAI Packaging",
        "accent_hex": "#EC4899",
        "title": "GenAI Packaging Showcases",
        "tagline": "Making AI product videos for redesigned packs without studio costs.",
        "stage_badge": "Unilever ULIP · Google Flow · 11-Frame Storyboard",
        "demo_video": "/projects/unilever/genai_packaging_demo.mp4",
        "demo_poster": "/projects/unilever/genai_packaging_poster.jpg",
        "animated_svg": "/projects/unilever/02-genai-packaging-showcase.svg",
        "thumbnail": "/projects/unilever/02-genai-packaging-showcase.svg",
        "category": "rd",
        "category_label": "Unilever R&D · GenAI",
        "dates": "Jul 2026 – Aug 2026",
        "summary": (
            "Created short AI-assisted showcase videos for redesigned oral care packs, "
            "testing where AI speeds up visual storytelling and where careful manual "
            "touch-ups keep pack labels accurate."
        ),
        "highlights": [
            "Turns redesigned product packs into polished showcase videos without hiring an external agency or studio",
            "Keeps bottle shapes, colors, and pack labels accurate and legible across smooth animated camera shots",
            "Delivers fast, zero-budget visual demos so R&D and brand teams can review pack concepts immediately",
        ],
        "role": "ULIP R&D Intern · Digital & Packaging",
        "client": "Unilever Bangladesh · Personal Care R&D",
        "confidentiality_note": (
            "Internal project names, brand artwork, and unannounced product claims "
            "are removed for confidentiality."
        ),
        "outcome": (
            "Delivered an 11-frame storyboard and a repeatable AI-plus-editing workflow that kept "
            "packaging shape and label text accurate at zero outside agency cost."
        ),
        "tags": ["11-Frame Storyboard", "Google Flow", "Prompt Engineering", "Frame Retouching"],
        "icon": "clapperboard",
        "case_study": {
            "full_title": "Generative AI Evaluation for FMCG Packaging Showcases",
            "problem": (
                "Showing off new packaging finishes, cleaner layouts, and product benefits to internal "
                "teams usually requires hiring an outside 3D studio—which is costly and takes weeks."
            ),
            "context": (
                "The R&D packaging team wanted sharp demo videos for redesigned oral care packs and "
                "wanted an honest test of whether modern AI video tools can follow strict FMCG brand "
                "and label rules."
            ),
            "goal": (
                "Use real multi-angle product photos in Google Flow, write tight prompts so pack text "
                "stays readable, and judge whether AI video tools are ready for real R&D presentations."
            ),
            "solution": [
                "Captured clean multi-angle photos and short clips of both old and redesigned boxes and tubes so the AI had accurate visual references.",
                "Wrote strict prompt rules in Google Flow telling the tool to keep the exact box shape and avoid garbled or invented text.",
                "Created a timed 11-frame storyboard and voiceover script comparing the upgraded finish, easier-to-read back labels, and product benefits.",
                "Fixed fine text details by hand on key frames so every logo and line on the pack stayed sharp and accurate.",
            ],
            "process": (
                "Shot reference angles, tested AI video tools, refined prompts scene by scene, touched up "
                "pack labels on final clips, and wrote a practical guide on what worked and what didn't."
            ),
            "challenges": (
                "Even top AI video models tend to warp small text, box edges, and fine logos when the "
                "camera moves—so raw AI clips cannot be used as-is for regulated consumer products."
            ),
            "outcomes": [
                "Delivered an 11-frame storyboard, reference photo set, and clean demo videos with zero outside agency spend.",
                "Gave the team a clear GenAI review showing where AI speeds up storytelling and where human frame editing is still essential.",
            ],
            "reflection": (
                "AI cuts video drafting time dramatically, but careful prompting plus human touch-ups are "
                "what turn an AI test into something ready for real business meetings."
            ),
        },
    },
    {
        "id": "unilever-fragrance-apparatus",
        "index": "08",
        "short_label": "Fragrance Rig",
        "accent_hex": "#F97316",
        "title": "Frugal Fragrance Apparatus",
        "tagline": "Building a custom lab scent-tester locally for ~65% less cost.",
        "stage_badge": "Unilever ULIP · 100% Local Build · ~65% Cost Reduction",
        "apparatus_compare": {
            "imported_src": "/projects/unilever/apparatus_imported.jpg?v=4",
            "imported_badge": "IMPORTED REFERENCE · HIGH COST",
            "imported_title": "Imported Commercial Fragrance Apparatus",
            "imported_caption": "Reference imported lab unit — high procurement cost & long shipping lead time",
            "local_src": "/projects/unilever/apparatus_local.jpg?v=4",
            "local_badge": "OLD DHAKA BUILD · -65% COST",
            "local_title": "Locally Sourced Fragrance-Testing Apparatus",
            "local_caption": "100% locally assembled from Nawabpur, Hatkhola & Mitford hardware & glassware (~65% savings)",
        },
        "animated_svg": "/projects/unilever/03-fragrance-apparatus.svg?v=2",
        "thumbnail": "/projects/unilever/03-fragrance-apparatus.svg?v=2",
        "category": "rd",
        "category_label": "Unilever R&D · Hardware",
        "dates": "Aug 2026 – Sep 2026",
        "summary": (
            "Designed and built a clean fragrance-testing setup by sourcing glass and hardware "
            "parts directly from Old Dhaka markets—cutting equipment cost by ~65% and skipping "
            "long import waits."
        ),
        "highlights": [
            "Replaces expensive imported fragrance-testing lab equipment with a working local build at ~65% lower cost",
            "Eliminates months of overseas shipping and customs delays by sourcing every glass and air part in Old Dhaka",
            "Delivers consistent scent-release testing and proves future lab units can be replicated 100% locally",
        ],
        "role": "ULIP R&D Intern · Hardware & Sourcing",
        "client": "Unilever Bangladesh · Personal Care R&D",
        "confidentiality_note": (
            "Internal supplier contacts, receipts, and proprietary fragrance details "
            "are removed for confidentiality."
        ),
        "outcome": (
            "Built a complete working scent-testing unit locally at ~65% less than "
            "imported lab glassware, proving local sourcing works cleanly for future R&D needs."
        ),
        "tags": ["~65% Cost Reduction", "Hardware Prototyping", "Local Sourcing", "Frugal Innovation"],
        "icon": "wrench",
        "case_study": {
            "full_title": "Frugal Prototyping — Locally Sourced Fragrance-Testing Apparatus",
            "problem": (
                "Letting people smell directly from shared product bottles is unhygienic and the bottle "
                "plastic can alter the scent. Importing specialty glass scent testers solves that, but "
                "they are expensive, fragile, and take weeks to arrive."
            ),
            "context": (
                "The Personal Care R&D team needed standalone scent-puff units for clean internal demos "
                "and wanted to know if future units could be sourced and assembled right in Dhaka."
            ),
            "goal": (
                "Define how the airflow and parts needed to work, keep urgent project dates safe, and "
                "build a working prototype using 100% locally bought Old Dhaka parts."
            ),
            "solution": [
                "Mapped out the exact size, comfort, and hygiene needs for clean scent puffs with the Personal Care R&D team.",
                "Ran two tracks in parallel: protected urgent international orders for immediate demos while scouting wholesale markets in Old Dhaka (Nawabpur, Hatkhola, and Mitford).",
                "Bought borosilicate flasks, glass funnels, air tubing, squeeze bulbs, and metal stands locally and assembled a complete, airtight working unit.",
            ],
            "process": (
                "Sketched the airflow path, compared import prices and wait times, visited Old Dhaka "
                "glassware and hardware shops, fit-tested and sealed the build, and wrote down the exact "
                "parts list for easy repeats."
            ),
            "challenges": (
                "Parts from different local shops do not share standard lab sizes, so fitting everything "
                "into one clean, airtight setup took hands-on testing without custom factory tools."
            ),
            "outcomes": [
                "Built a complete, airtight working fragrance-testing unit from 100% locally sourced Old Dhaka parts.",
                "Cut cost by ~65% compared to imported lab glassware while avoiding long shipping waits.",
                "Proved that 100% local sourcing is practical and repeatable for future R&D rollouts.",
            ],
            "reflection": (
                "Practical problem-solving and walking local markets in person can match imported lab "
                "tools at a fraction of the cost and wait time."
            ),
        },
    },
    {
        "id": "carehub",
        "index": "09",
        "short_label": "CareHub",
        "accent_hex": "#10B981",
        "title": "CareHub",
        "tagline": "One trusted platform for family hygiene, babysitters & home tutors.",
        "stage_badge": "CareHub · Live Walkthrough · carehub-si24.onrender.com",
        "live_walkthrough": {
            "accent": "#0E7A5D",
            "footer_left": "LIVE ON RENDER · Real Product UI",
            "footer_right": "Click any screen to enlarge ⤢",
            "slides": [
                {
                    "id": "home",
                    "tab": "Home",
                    "url": "carehub-si24.onrender.com/",
                    "src": "/projects/carehub/01_home.jpg",
                    "title": "CareHub — Storefront Home & Category Discovery",
                    "caption": "Live Storefront · Search bar, hero overview & quick links to Hygiene, Baby Sitter & Home Tutor",
                },
                {
                    "id": "hygiene",
                    "tab": "Hygiene",
                    "url": "carehub-si24.onrender.com/user/Hygine Products.php",
                    "src": "/projects/carehub/02_hygiene.jpg",
                    "title": "CareHub — Family Hygiene Products Catalog",
                    "caption": "Hygiene Catalog · Product cards with live star ratings, BDT pricing, sorting & Add to Cart",
                },
                {
                    "id": "sitter",
                    "tab": "Baby Sitter",
                    "url": "carehub-si24.onrender.com/user/Baby Sitter.php",
                    "src": "/projects/carehub/03_babysitter.jpg?v=2",
                    "title": "CareHub — Vetted Baby Sitter Services",
                    "caption": "Childcare Booking · Evening/weekend nanny and full-day certified sitter service listings",
                },
                {
                    "id": "tutor",
                    "tab": "Home Tutor",
                    "url": "carehub-si24.onrender.com/user/Home Tutor.php",
                    "src": "/projects/carehub/04_tutor.jpg?v=2",
                    "title": "CareHub — 1-on-1 Home Tutor Services",
                    "caption": "Home Tutoring · English, early learning, Math & Science tutoring packages ready to book",
                },
            ],
        },
        "thumbnail": "/projects/carehub_preview.svg",
        "category": "web",
        "category_label": "Full-Stack Web App",
        "dates": "2025 – 2026",
        "summary": (
            "CareHub brings daily hygiene essentials, vetted childcare, and home tutoring into one "
            "clean website with order tracking, customer reviews, and a live store dashboard."
        ),
        "highlights": [
            "Lets families shop hygiene essentials, book babysitters, and hire home tutors in one place with instant search & star reviews",
            "Provides a full shopping cart, selectable checkout options, instant order receipts, and personal order history",
            "Equips store owners with a live dashboard to manage listings, monitor sales, and update delivery status",
        ],
        "tags": ["PHP", "MySQL", "Bootstrap 5", "Docker", "Live Web App"],
        "github_url": "https://github.com/ahnaf-iqbal/carehub",
        "live_url": "https://carehub-si24.onrender.com/",
        "icon": "heart-handshake",
    },
    {
        "id": "unilever-retail-shelf-audit",
        "index": "10",
        "short_label": "Shelf Audit",
        "accent_hex": "#06B6D4",
        "title": "Retail Shelf Intelligence",
        "tagline": "Collecting real store shelf insights across four countries.",
        "stage_badge": "Unilever ULIP · 4 Markets · SharePoint & Field Audit",
        "shelf_scanner": {
            "channel_badge": "MODERN TRADE · DHAKA",
            "slides": [
                {
                    "id": "skin",
                    "tab": "Skin Cleansing",
                    "src": "/projects/unilever/shelf_02_skin.jpg",
                    "title": "Skin Cleansing & Toilet Soap Aisle — Dhaka Modern Trade",
                    "caption": "Field Audit · Brand blocking, illuminated claim strips & green promo callout",
                    "boxes": [
                        {"left": "32%", "top": "11%", "width": "34%", "height": "23%", "label": "Strong Brand Blocking", "pos": "bottom"},
                        {"left": "32%", "top": "64%", "width": "50%", "height": "11%", "label": "Illuminated Claim Strip", "pos": "bottom"},
                        {"left": "82%", "top": "19%", "width": "17%", "height": "25%", "label": "Promo Price Callout", "pos": "bottom"},
                    ],
                },
                {
                    "id": "oral",
                    "tab": "Oral Care",
                    "src": "/projects/unilever/shelf_01_oral.jpg",
                    "title": "Oral Care Supermarket Aisle — Dhaka Modern Trade",
                    "caption": "Field Audit · 10-second backlit center anchor, horizontal facings & LED strips",
                    "boxes": [
                        {"left": "34%", "top": "34%", "width": "34%", "height": "26%", "label": "10-Sec Visual Anchor", "pos": "bottom"},
                        {"left": "2%", "top": "19%", "width": "32%", "height": "18%", "label": "Horizontal Brand Blocking", "pos": "bottom"},
                        {"left": "2%", "top": "72%", "width": "33%", "height": "10%", "label": "Front-of-Pack Claim Strip", "pos": "bottom"},
                    ],
                },
                {
                    "id": "endcap",
                    "tab": "Premium End-Cap",
                    "src": "/projects/unilever/shelf_03_endcap.jpg",
                    "title": "Illuminated Premium End-Cap Display — Dhaka Modern Trade",
                    "caption": "Field Audit · Backlit premiumization cue, eye-level spacing & combo value pack",
                    "boxes": [
                        {"left": "11%", "top": "17%", "width": "49%", "height": "24%", "label": "Eye-Level Front Spacing", "pos": "top"},
                        {"left": "61%", "top": "10%", "width": "17%", "height": "32%", "label": "Promo Value Pack", "pos": "bottom"},
                        {"left": "5%", "top": "40%", "width": "80%", "height": "12%", "label": "Backlit Premium Display", "pos": "bottom"},
                    ],
                },
            ],
        },
        "animated_svg": "/projects/unilever/04-retail-shelf-audit-intelligence.svg",
        "thumbnail": "/projects/unilever/04-retail-shelf-audit-intelligence.svg",
        "category": "rd",
        "category_label": "Unilever R&D · Insights",
        "dates": "Aug 2026 – Sep 2026",
        "summary": (
            "Set up a simple regional workflow to collect real store shelf photos and "
            "packaging notes across four countries, paired with on-the-ground shop visits "
            "in Dhaka and Munshiganj."
        ),
        "highlights": [
            "Gives teams across four countries one simple way to capture store shelf photos and track product displays",
            "Benchmarked real supermarket and neighborhood shop shelves across Dhaka and Munshiganj across 10 product variants",
            "Shows how shelf stacking, front-of-pack claims, and mini-packs influence what shoppers notice first",
        ],
        "role": "ULIP R&D Intern · Consumer & Retail Insights",
        "client": "Unilever Bangladesh · PTAB Regional Cluster",
        "confidentiality_note": (
            "Specific brand scores, competitor sheets, and field photos are anonymized "
            "for confidentiality."
        ),
        "outcome": (
            "Organized store audit data across four countries for Skin Cleansing, Oral Care, and "
            "Deodorants—turning messy store visits into clear packaging and shelf visibility takeaways."
        ),
        "tags": ["4-Country Pipeline", "Microsoft Forms", "SharePoint & Excel", "Field Research"],
        "icon": "store",
        "case_study": {
            "full_title": "Cross-Regional Retail Shelf Audit & Market Intelligence",
            "problem": (
                "R&D teams across Pakistan, Turkey, Arabia, and Bangladesh had no single easy way to "
                "log what products actually look like on real store shelves—from eye-catching displays "
                "to confusing pack claims in supermarkets and local shops."
            ),
            "context": (
                "Informal store visits often end up as scattered phone photos and rough notes that are "
                "hard to combine across countries. At the same time, company IT rules require tools that "
                "are fast and safe to launch."
            ),
            "goal": (
                "Launch a simple multi-country store audit workflow, visit local urban and semi-urban "
                "shops in person, and turn shelf findings into clear packaging takeaways."
            ),
            "solution": [
                "First prototyped a custom shelf-spotting web app; when corporate hosting timelines did not fit the visit dates, switched cleanly to an approved Microsoft Forms + SharePoint + Excel workflow.",
                "Set clear checklist questions across Skin Cleansing, Oral Care, and Deodorants: what grabs attention in 10 seconds, whether front-of-pack claims are easy to read, premium cues, promos, and full-shelf photos.",
                "Visited Modern Trade (MT) supermarkets and General Trade (GT) neighborhood shops across Dhaka and Munshiganj, compared 10-SKU mini-packs vs. full-size packs, and indexed supporting research papers.",
            ],
            "process": (
                "Built the store questionnaire, linked uploaded photos directly into shared Excel trackers, "
                "gathered responses from all four countries, carried out local MT/GT shop visits, and "
                "summarized clear packaging takeaways."
            ),
            "challenges": (
                "Working within strict company IT rules while keeping photo uploads and store notes "
                "consistent across teams in four different countries."
            ),
            "outcomes": [
                "Ran a smooth 4-country field audit with zero downtime and neatly sorted store photos.",
                "Showed how sideways vs. upright stacking in local General Trade shops impacts label readability, along with where pack claims felt cluttered.",
                "Delivered clear competitor packaging comparisons and organized research citations to support claim reviews.",
            ],
            "reflection": (
                "Choosing the right practical tool beats over-engineering—pivoting to enterprise-ready "
                "Microsoft tools kept four countries aligned and on schedule."
            ),
        },
    },
    {
        "id": "unilever-stability-harmonization",
        "index": "11",
        "short_label": "R&D Stability",
        "accent_hex": "#2563EB",
        "title": "R&D Stability Harmonization",
        "tagline": "Unifying shelf-life testing across Pakistan, Turkey, Arabia, and Bangladesh.",
        "stage_badge": "Unilever ULIP · PTAB Cluster · ICH Q1A(R2)",
        "use_canvas_demo": True,
        "animated_svg": "/projects/unilever/01-stability-harmonization.svg?v=2",
        "thumbnail": "/projects/unilever/01-stability-harmonization.svg?v=2",
        "category": "rd",
        "category_label": "Unilever R&D · ULIP",
        "dates": "Aug 2026 – Sep 2026",
        "summary": (
            "Audited lab testing setups across four countries and aligned their shelf-life "
            "testing rules with international standards—eliminating duplicate lab runs "
            "and standardizing how products are cleared for launch."
        ),
        "highlights": [
            "Unifies conflicting shelf-life testing rules across Pakistan, Turkey, Arabia, and Bangladesh into one regional standard",
            "Cuts wasted lab space and time by removing duplicate cold-storage runs and setting one shared heat-test baseline",
            "Gives leadership one clear approval guide covering check-in timelines and quality checks across three product lines",
        ],
        "role": "ULIP R&D Intern · Personal Care",
        "client": "Unilever Bangladesh · PTAB Regional Cluster",
        "confidentiality_note": (
            "Internal document codes, factory chamber counts, and site-specific details "
            "are removed for confidentiality."
        ),
        "outcome": (
            "Standardized 4°C/5°C cold-storage protocols into one 5°C (±1°C) requirement across "
            "Pakistan, Turkey, Arabia, and Bangladesh, anchored 45°C as the shared baseline, and "
            "delivered a regional Excel benchmark model with a 4-tier launch release framework."
        ),
        "tags": ["4 Countries (PTAB)", "10 Testing Parameters", "4-Tier Governance", "Excel Modeling"],
        "icon": "flask-conical",
        "case_study": {
            "full_title": "Multi-Region R&D Stability Protocol Harmonization",
            "problem": (
                "Teams across four countries (Pakistan, Turkey, Arabia, and Bangladesh) tested product "
                "shelf life using different temperatures, check-in schedules, and scoring scales. That "
                "led to repeat lab work and results that were hard to compare across borders."
            ),
            "context": (
                "Before a soap, wash, or toothpaste hits store shelves, labs test how it holds up in "
                "real climates—from mild rooms to hot, humid weather (ICH Q1A(R2) zones). Lab testing "
                "chambers are limited, so avoiding repeat runs matters."
            ),
            "goal": (
                "Compare local lab rules against global Personal Care standards, remove duplicate "
                "temperatures, align check-in dates, and set clear launch approval steps."
            ),
            "solution": [
                "Compared global Personal Care standards (ICH Q1A(R2), ISO 11609, and BIS climate rules) across Oral Care, Skin Cleansing Liquids, and Toilet Soap.",
                "Combined overlapping 4°C and 5°C cold-storage tests into a single 5°C (±1°C) rule to free up chamber space and cut energy use.",
                "Confirmed 45°C accelerated heat testing as the one shared baseline across 100% of active Personal Care categories, making lab planning simpler.",
                "Aligned 10 core test rules: fixed storage temperatures (5°C to 50°C), freeze-thaw and heat-shock cycles, light exposure (photostability), check-in schedules (1–12 weeks for liquids; 1–12 months for oral care), and shared pass/fail grading.",
                "Built a 4-tier launch approval framework covering standard 12-week sign-offs plus a faster 8-week fast-track option.",
            ],
            "process": (
                "Audited test rules and climates across all four countries, organized everything into one "
                "master Excel workbook, checked trade-offs by product type, and presented a clear "
                "summary deck to the regional team."
            ),
            "challenges": (
                "Different products age differently—liquids can separate within 1–2 weeks, while oral care "
                "formulas need up to 12 months of tracking—so rules had to be simplified without lowering "
                "product safety or quality."
            ),
            "outcomes": [
                "Delivered one shared regional Excel tracker and leadership deck for the four-country team.",
                "Removed duplicate cold-room setups via the 4°C/5°C merge and set 45°C as the core lab anchor.",
                "Created a clear 4-tier approval chart balancing faster launches with strict quality checks.",
            ],
            "reflection": (
                "Standardizing R&D is both a science challenge and an operations puzzle—the best guide "
                "fits global quality rules around real climates and real lab capacity."
            ),
        },
    },
]

EXPERIENCE_HEADER = {
    "kicker": "01 · EXPERIENCE",
    "title": "Work that blends research, engineering, and mentorship.",
    "subtitle": (
        "My experience spans corporate R&D, applied machine learning, and university "
        "teaching, driven by a focus on practical execution and clear technical "
        "communication."
    ),
}

EXPERIENCE: list[dict] = [
    {
        "role": "ULIP Research & Development Intern",
        "company": "Unilever",
        "logo": "/logos/unilever.png?v=6",
        "logo_dark": "/logos/unilever_dark.png?v=6",
        "period": "JUL 2026 – OCT 2026 · INTERNSHIP",
        "location": "Dhaka · On-site",
        "short_tab": "Unilever",
        "photos": [
            {
                "src": "/experience/ulip_01_cohort.jpg",
                "title": "Second-batch ULIP 2026 Cohort — Onboarding Day",
                "caption": "5 Jul 2026 · Unilever Bangladesh · Photo: Unilever Careers Bangladesh",
            },
            {
                "src": "/experience/ulip_04_rd_team.jpg",
                "title": "Personal Care R&D Team — Unilever Bangladesh",
                "caption": "With the R&D team at Unilever Bangladesh Corporate Office, Dhaka",
            },
            {
                "src": "/experience/ulip_02_office.jpg",
                "title": "First Week at the Desk — Unilever Office Lounge",
                "caption": "8 Jul 2026 · Unilever Bangladesh Corporate Office, Dhaka",
            },
            {
                "src": "/experience/ulip_03_terrace.jpg",
                "title": "Personal Care ULIPs — Lifebuoy Terrace Moment",
                "caption": "17 Sep 2026 · Photo: Sheikh Prome Akther",
            },
        ],
        "headline_metric": "65% Lab Equipment Cost Reduction",
        "mobile_summary": "Built local lab prototypes, streamlined compliance & created GenAI product demos.",
        "overview": (
            "Supported the Personal Care division by streamlining technical compliance "
            "records, building low-cost lab prototypes, and creating GenAI product demos."
        ),
        "bullets": [
            "Cut lab equipment costs by 65% by scoping and locally assembling a custom fragrance testing apparatus, eliminating import lead times.",
            "Produced clear AI-assisted product demo videos to communicate technical benefits and reduce external agency reliance.",
            "Organized raw material safety sheets and quality certificates while benchmarking competitor packaging and claims.",
        ],
        "tags": ["R&D", "Generative AI", "Rapid Prototyping", "FMCG"],
    },
    {
        "role": "Undergraduate Teaching Assistant",
        "company": "BRAC University (CSE)",
        "logo": "/logos/bracu.png?v=9",
        "logo_dark": "/logos/bracu_dark.png?v=9",
        "period": "NOV 2024 – MAY 2026 · 3 TERMS",
        "location": "Dhaka · On-site",
        "short_tab": "BRACU TA",
        "photos": [
            {
                "src": "/experience/st_01_circuit.jpg",
                "title": "Digital Logic Design Lab — Breadboard & TTL Circuit Building",
                "caption": "BRAC University CSE · Hands-on hardware prototyping & debugging",
            },
            {
                "src": "/experience/st_02_lab_help.jpg",
                "title": "One-on-One Lab Mentoring — Helping Students Debug Circuits",
                "caption": "BRAC University CSE · Digital Logic Design laboratory session",
            },
            {
                "src": "/experience/st_03_st_room.jpg",
                "title": "ST Lab (12B-19L) — Guiding CSE Undergraduates",
                "caption": "BRAC University CSE · Consultation & lab mentoring hours",
            },
        ],
        "headline_metric": "500+ CSE Students Guided",
        "mobile_summary": "Mentored undergraduates across 3 semesters in Digital Logic Design labs & debugging.",
        "overview": (
            "Guided 500+ CSE undergraduates across three semesters through complex "
            "core engineering coursework, labs, and debugging."
        ),
        "bullets": [
            "Led 1-on-1 and group tutoring sessions across Fall 2024, Spring 2025, and Spring 2026.",
            "Evaluated assignments and exams, debugged student code, and gave structured feedback.",
            "Partnered with faculty to spot recurring student bottlenecks and clarify difficult topics.",
        ],
        "tags": ["Digital Logic", "Mentorship", "Code Review", "Teaching"],
    },
]

EXTRACURRICULAR_HEADER = {
    "kicker": "02 · EXTRACURRICULAR",
    "title": "Leadership, media & community.",
    "subtitle": (
        "Directing creative teams, organizing national photography exhibitions, "
        "and driving campus engagement beyond coursework."
    ),
}

EXTRACURRICULAR: list[dict] = [
    {
        "role": "Director of Communication & Marketing",
        "organization": "BRAC University Esports Club",
        "logo": "/logos/buesc.png?v=9",
        "logo_dark": "/logos/buesc_dark.png?v=9",
        "period": "OCT 2024 – MAY 2025 · EXECUTIVE BODY",
        "location": "Dhaka · Hybrid",
        "short_tab": "BUESC '24",
        "highlight_img": "/extracurricular/buesc-01-vanguard-orientation-stage-16x9.jpg",
        "highlight_title": "VANGUARD 1.0 — BUESC Orientation, Fall 2024 (21 Dec 2024)",
        "photos": [
            {
                "src": "/extracurricular/buesc-01-vanguard-orientation-stage-16x9.jpg",
                "title": "VANGUARD 1.0 — BUESC Orientation, Fall 2024 (21 Dec 2024)",
                "caption": "Photo: BRAC University Esports Club (BUESC)",
            },
            {
                "src": "/extracurricular/buesc-02-vanguard-orientation-audience-16x9.jpg",
                "title": "A full house for VANGUARD 1.0, BUESC Orientation Fall 2024",
                "caption": "Photo: BUESC",
            },
            {
                "src": "/extracurricular/buesc-04-club-fair-spring-2025-hall-16x9.jpg",
                "title": "BUESC at Club Fair, Spring 2025 (7 Mar 2025)",
                "caption": "Photo: BUESC",
            },
        ],
        "headline_metric": "20+ Member Creative Team Directed",
        "mobile_summary": "Directed tournament media campaigns & executive communications for BRACU Esports Club.",
        "bullets": [
            "Directed a 20+ member content creation team, ensuring consistent messaging and on-time campaign delivery.",
            "Produced promotional media for gaming tournaments and online events to drive campus engagement.",
            "Promoted to the executive board's Director role in recognition of leadership and teamwork.",
        ],
        "tags": ["Team Leadership", "Content Strategy", "Event Ops"],
    },
    {
        "role": "Deputy Vice President",
        "organization": "Rajuk College Photography Club",
        "logo": "/logos/rcpc.png?v=9",
        "logo_dark": "/logos/rcpc_dark.png?v=9",
        "logo_scale": "1.32",
        "period": "JAN 2019 – DEC 2020 · ORGANIZING BODY",
        "location": "Uttara, Dhaka",
        "short_tab": "NPCE '19",
        "highlight_img": "/extracurricular/rcpc-01-npce-2019-exhibition-hall-16x9.jpg",
        "highlight_title": "National Photography Competition & Exhibition 2019, Rajuk Uttara Model College",
        "photos": [
            {
                "src": "/extracurricular/rcpc-01-npce-2019-exhibition-hall-16x9.jpg",
                "title": "National Photography Competition & Exhibition 2019, Rajuk Uttara Model College",
                "caption": "12–14 Sep 2019 · Photo: Rajuk College Photography Club (RCPC)",
            },
            {
                "src": "/extracurricular/rcpc-03-npce-2019-guests-gallery-16x9.jpg",
                "title": "Guests touring the NPCE 2019 exhibition gallery",
                "caption": "12 Sep 2019 · Photo: RCPC",
            },
        ],
        "headline_metric": "National Exhibition · Shadhin 92.4 FM",
        "mobile_summary": "Led RCPC club operations, NPCE 2019 curation & live radio media outreach.",
        "bullets": [
            "Led club operations and spearheaded curation for the National Photography Competition & Exhibition (NPCE 2019).",
            "Represented the exhibition panel on a live promotional broadcast for Shadhin 92.4 FM.",
        ],
        "tags": ["Public Relations", "Event Management", "Sponsorships"],
    },
    {
        "role": "Community Photographer",
        "organization": "Bangla Initiator",
        "logo": "/logos/bangla_initiator.png?v=1",
        "logo_dark": "/logos/bangla_initiator_dark.png?v=1",
        "logo_max_width": "80px",
        "period": "NOV 2018 – JUN 2019 · EDITORIAL",
        "location": "Dhaka · Hybrid",
        "short_tab": "Bangla '18",
        "highlight_img": "/photography/award_kolkata.jpg",
        "highlight_title": "The Street Uncoiled — Dhaka & Kolkata Exhibition",
        "photos": [
            {
                "src": "/photography/award_kolkata.jpg",
                "title": "The Street Uncoiled — Dhaka & Kolkata Exhibition",
                "caption": "Featured student photographer · Bangla Initiator × Prayasam",
            },
        ],
        "headline_metric": "Dhaka & Kolkata Photojournalism Feature",
        "mobile_summary": "Delivered photojournalism & editorial coverage for Bangla Initiator NewsLab.",
        "bullets": [
            "Documented local events and community stories for the Bangla Initiator Community NewsLab.",
            "Delivered photojournalism and editorial features aligned with tight newsroom deadlines.",
        ],
        "tags": ["Photojournalism", "Editorial Photography"],
    },
    {
        "role": "Fundraiser, Photographer & Campaign Volunteer",
        "organization": "Scars Foundation · GREEN (#TeamTrees)",
        "logo": "/logos/scars_green_light.png?v=2",
        "logo_dark": "/logos/scars_green_dark.png?v=2",
        "logo_max_width": "144px",
        "period": "2016 – 2019 · VOLUNTEERING",
        "location": "Dhaka",
        "short_tab": "Scars '16",
        "highlight_img": "/extracurricular/scars-03-warmth-for-everyone-blankets-16x9.jpg",
        "highlight_title": "Winter blanket distribution — Warmth for Everyone 2.0, Kurigram (Dec 2017)",
        "photos": [
            {
                "src": "/extracurricular/scars-03-warmth-for-everyone-blankets-16x9.jpg",
                "title": "Winter blanket distribution — Warmth for Everyone 2.0, Kurigram (Dec 2017)",
                "caption": "Photo: Scars Foundation",
            },
            {
                "src": "/extracurricular/scars-04-warmth-for-everyone-team-16x9.jpg",
                "title": "Team Scars with guests — Warmth for Everyone 2.0, Kurigram",
                "caption": "Dec 2017 · Photo: Scars Foundation",
            },
            {
                "src": "/extracurricular/scars-05-eid-for-everyone-2016-16x9.jpg",
                "title": "Eid for Everyone fundraiser, Sep 2016",
                "caption": "Photo: The Daily Star",
            },
            {
                "src": "/extracurricular/scars-06-naya-diganta-iftar-for-everyone-2017-press-16x9.jpg",
                "title": "Featured in Naya Diganta: \"Scars for the People\" — Iftar for Everyone '17",
                "caption": "Press clipping: Naya Diganta",
            },
        ],
        "headline_metric": "Official Photographer · 4 Campaigns",
        "mobile_summary": "Documented charity relief drives & GREEN #TeamTrees planting initiatives.",
        "bullets": [
            "Supported Warmth for Everyone (Winter 2016–2017), Iftar for Everyone '17 & Eid for Everyone social outreach campaigns.",
            "Joined local execution for the GREEN #TeamTrees tree-planting initiative.",
            "Served as the official photographer for both Scars Foundation outreach events and the GREEN #TeamTrees campaign, capturing documentary coverage of the drives.",
        ],
        "tags": ["Official Photography", "Social Services", "Community Impact"],
    },
]

EDUCATION_HEADER = {
    "kicker": "03 · EDUCATION",
    "title": "Academic foundation & research.",
    "subtitle": (
        "Grounded in computer science fundamentals, computer vision research, "
        "and consistent academic distinction."
    ),
}

EDUCATION_PRIMARY: dict = {
    "degree": "Bachelor of Science in Computer Science and Engineering",
    "institution": "BRAC University",
    "logo": "/logos/bracu.png?v=9",
    "logo_dark": "/logos/bracu_dark.png?v=9",
    "period": "JAN 2022 – MAY 2026 · DHAKA, BANGLADESH",
    "cgpa": "3.92 / 4.00 CGPA",
    "honors_badge": "Highest Distinction",
    "bullets": [
        {
            "lead": "Academic Honors:",
            "text": "Named to the Vice Chancellor's List and Dean's List across multiple semesters, retaining BRAC University Merit Scholarship honors.",
        },
        {
            "lead": "Undergraduate Thesis (WasteRefine):",
            "text": "Engineered a boundary-aware semantic segmentation framework for recyclable materials using a DINOv2 backbone and Multi-Scale Feature Fusion Decoder in PyTorch.",
        },
        {
            "lead": "Core Focus:",
            "text": "Artificial Intelligence, Computer Vision, Digital Logic Design, and Machine Learning Systems.",
        },
    ],
    "tags": [
        "Computer Vision",
        "Artificial Intelligence",
        "Digital Logic Design",
        "Data Structures & Algorithms",
        "Machine Learning Operations",
    ],
}

EDUCATION_SECONDARY: list[dict] = [
    {
        "period": "2020 · SCIENCE",
        "degree": "Higher Secondary Certificate (HSC)",
        "institution": "Rajuk Uttara Model College",
        "board": "Dhaka Board",
        "gpa": "GPA 5.00 / 5.00",
        "badge": "Without 4th Subject",
        "logo": "/logos/rumc.png?v=9",
    },
    {
        "period": "2018 · SCIENCE",
        "degree": "Secondary School Certificate (SSC)",
        "institution": "Rajuk Uttara Model College",
        "board": "Dhaka Board",
        "gpa": "GPA 5.00 / 5.00",
        "badge": "Without 4th Subject",
        "logo": "/logos/rumc.png?v=9",
    },
]

EDUCATION_EARLIER: list[dict] = [
    {
        "period": "2015 · JUNIOR SECONDARY",
        "degree": "Junior School Certificate (JSC)",
        "institution": "Rajuk Uttara Model College",
        "board": "Dhaka Board",
        "gpa": "GPA 5.00 / 5.00",
        "logo": "/logos/rumc.png?v=9",
    },
    {
        "period": "2011 · PRIMARY",
        "degree": "Primary School Certificate (PSC)",
        "institution": "Milestone College",
        "board": "Dhaka Board",
        "gpa": "GPA 5.00 / 5.00",
        "logo": "/logos/milestone.png?v=1",
    },
]

SKILLS_HEADER = {
    "kicker": "05 · SKILLS & CERTIFICATIONS",
    "title": "Technical depth, working principles & verified credentials.",
    "subtitle": (
        "Spanning computer vision research, full-stack engineering, embedded hardware, "
        "and recognized industry & academic honors."
    ),
}

SKILL_CATEGORIES: list[dict] = [
    {
        "label": "AI, ML & COMPUTER VISION",
        "summary": (
            "Designing boundary-aware vision models, structured ML pipelines, "
            "and applied generative AI workflows for real-world datasets."
        ),
        "skills": [
            "Python",
            "PyTorch",
            "DINOv2",
            "Computer Vision",
            "Semantic Segmentation",
            "Scikit-Learn",
            "Pandas",
            "MLOps",
            "Generative AI",
            "Roboflow",
        ],
    },
    {
        "label": "SOFTWARE, WEB & HARDWARE",
        "summary": (
            "Shipping full-stack web applications in Python and Next.js alongside "
            "embedded IoT prototypes and digital logic systems."
        ),
        "skills": [
            "Reflex",
            "Next.js",
            "MongoDB",
            "Java",
            "C",
            "Verilog HDL",
            "Arduino / IoT",
            "PyOpenGL",
            "Git & GitHub",
            "Vercel",
        ],
    },
    {
        "label": "R&D, STRATEGY & COMMUNICATION",
        "summary": (
            "Translating technical research into commercial value through rapid "
            "prototyping, technical demos, and cross-functional leadership."
        ),
        "skills": [
            "Rapid Prototyping",
            "FMCG R&D",
            "Technical Writing",
            "Product Demos",
            "Teaching & Mentorship",
            "Content Strategy",
            "Event Operations",
            "Photojournalism",
        ],
    },
]

WORKING_PRINCIPLES: list[dict[str, str]] = [
    {
        "title": "Start from the bottleneck",
        "body": (
            "Identify the core problem clearly and ensure every technical "
            "solution solves a measurable objective."
        ),
    },
    {
        "title": "Prototype fast, validate with data",
        "body": (
            "Test concepts early across code, hardware, and workflows so "
            "engineering decisions rest on evidence, not assumptions."
        ),
    },
    {
        "title": "Communicate with clarity",
        "body": (
            "Complex systems only create lasting value when technical "
            "details, demos, and documentation are easily understood by others."
        ),
    },
    {
        "title": "Build for longevity, not just the demo",
        "body": (
            "Engineer clean, maintainable systems that stay reliable, "
            "adaptable, and easy to understand long after launch."
        ),
    },
]

CERTIFICATIONS_HEADER = {
    "kicker": "02 / CERTIFICATIONS & RECOGNITION",
    "title": "Verified credentials, honors & recognition.",
    "subtitle": (
        "Industry certifications, international exhibitions, national awards, and "
        "career workshops. Filter by category or click any card to view full-size."
    ),
}

CERTIFICATION_TABS: list[dict[str, str]] = [
    {"id": "technical", "label": "Technical & AI"},
    {"id": "honors", "label": "Honors & Awards"},
    {"id": "leadership", "label": "Leadership & Volunteering"},
    {"id": "career", "label": "Career & Workshops"},
]

CERTIFICATIONS: list[dict] = [
    # --- Technical & AI (8) ---
    {
        "category": "technical",
        "issuer": "PRO5.AI",
        "title": "Engineer, Advanced Research",
        "year": "2026",
        "description": (
            "Validated applied research engineering rigor, experimental evaluation, "
            "and structured technical problem-solving."
        ),
        "image": "/certificates/cert_pro5ai.jpg",
    },
    {
        "category": "technical",
        "issuer": "EDUCATIVE",
        "title": "Django: Python Web Development Unleashed",
        "year": "2026",
        "description": (
            "12-hour hands-on course covering full-stack Python web architecture, "
            "ORM modeling, authentication, and deployment with Django."
        ),
        "image": "/certificates/cert_educative_django.png",
    },
    {
        "category": "technical",
        "issuer": "DATACAMP",
        "title": "AI Fundamentals",
        "year": "2026",
        "description": (
            "Core artificial intelligence concepts, generative AI workflows, "
            "and practical business deployment trade-offs."
        ),
        "image": "/certificates/cert_ai_fundamentals.jpg",
    },
    {
        "category": "technical",
        "issuer": "DATACAMP",
        "title": "MLOps Concepts",
        "year": "2025",
        "description": (
            "Production ML lifecycle management, model versioning, monitoring, "
            "and reproducible deployment pipelines."
        ),
        "image": "/certificates/cert_mlops.jpg",
    },
    {
        "category": "technical",
        "issuer": "DATACAMP",
        "title": "GitHub Foundations",
        "year": "2026",
        "description": (
            "Collaborative Git workflows, pull request reviews, branch protection, "
            "and repository automation best practices."
        ),
        "image": "/certificates/cert_github_foundations.jpg",
    },
    {
        "category": "technical",
        "issuer": "LINKEDIN LEARNING",
        "title": "Responsible AI: Principles & Practical Applications",
        "year": "2025",
        "description": (
            "Ethical AI governance, bias mitigation, transparency, and responsible "
            "deployment frameworks for real-world systems."
        ),
        "image": "/certificates/cert_responsible_ai.jpg",
    },
    {
        "category": "technical",
        "issuer": "DATACAMP",
        "title": "Software Development with GitHub Copilot",
        "year": "2025",
        "description": (
            "AI-assisted code generation, test authoring, and accelerating "
            "engineering velocity with modern developer tools."
        ),
        "image": "/certificates/cert_github_copilot.jpg",
    },
    {
        "category": "technical",
        "issuer": "DATACAMP",
        "title": "Introduction to Git",
        "year": "2025",
        "description": (
            "Version control fundamentals, commit history inspection, branching, "
            "and conflict resolution in software teams."
        ),
        "image": "/certificates/cert_git.jpg",
    },
    # --- Honors & Awards (4) ---
    {
        "category": "honors",
        "issuer": "INTERNATIONAL EXHIBITION · KOLKATA",
        "title": "Through My Eyes — Photo Exhibition Appreciation",
        "year": "2019",
        "description": (
            "Photographs internationally recognized and exhibited at Kalanijani, "
            "Salt Lake City Prayasam in Kolkata, India."
        ),
        "image": "/certificates/cert_kolkata_exhibition.jpg",
    },
    {
        "category": "honors",
        "issuer": "NOTRE DAME COLLEGE · NATIONAL",
        "title": "3rd Place — DSLR Photography (OBAC '17)",
        "year": "2017",
        "description": (
            "Awarded 3rd place nationwide in the DSLR photography competition at the "
            "OBAC National Adventure Festival '17."
        ),
        "image": "/certificates/cert_ndc_obac.jpg",
    },
    {
        "category": "honors",
        "issuer": "RUMC NATURECO",
        "title": "Photographer Excellence Recognition",
        "year": "2018",
        "description": (
            "Recognized for visual storytelling and event photography excellence "
            "at the RUMC NaturEco 2018 festival."
        ),
        "image": "/certificates/cert_natureco.jpg",
    },
    {
        "category": "honors",
        "issuer": "RUMC INTRA MUN",
        "title": "Delegate — China (SOCHUM Committee)",
        "year": "2019",
        "description": (
            "Represented China in the Social, Humanitarian & Cultural (SOCHUM) "
            "committee at RUMC Intra Model United Nations 2019."
        ),
        "image": "/certificates/cert_intra_mun.jpg",
    },
    # --- Leadership & Volunteering (7) ---
    {
        "category": "leadership",
        "issuer": "BRAC UNIVERSITY ESPORTS CLUB",
        "title": "Promotion Certificate — Director of Communication & Marketing",
        "year": "2025",
        "description": (
            "Executive board promotion recognizing leadership of a 20+ member "
            "content team and campus tournament campaigns."
        ),
        "image": "/highlights/ec_buesc.jpg",
    },
    {
        "category": "leadership",
        "issuer": "RAJUK COLLEGE PHOTOGRAPHY CLUB",
        "title": "National Photography Exhibition (NPCE 2019)",
        "year": "2019",
        "description": (
            "Recognition for curating and coordinating the National Photography "
            "Competition & Exhibition with 3,600+ nationwide submissions."
        ),
        "image": "/certificates/cert_rcpc_npce2019.jpg",
    },
    {
        "category": "leadership",
        "issuer": "RAJUK COLLEGE PHOTOGRAPHY CLUB",
        "title": "National Photography Exhibition (NPCE 2018)",
        "year": "2018",
        "description": (
            "Certificate of Participation & Coordination as featured exhibitor "
            "and organizing coordinator for NPCE 2018."
        ),
        "image": "/certificates/cert_rcpc_npce2018.jpg",
    },
    {
        "category": "leadership",
        "issuer": "RAJUK COLLEGE PHOTOGRAPHY CLUB",
        "title": "National Photography Exhibition (NPCE 2016)",
        "year": "2016",
        "description": (
            "Certificate of Participation & Coordination marking initial dual role "
            "as exhibitor and logistics coordinator for NPCE 2016."
        ),
        "image": "/certificates/cert_rcpc_npce2016.jpg",
    },
    {
        "category": "leadership",
        "issuer": "SCARS FOUNDATION",
        "title": "Warmth for Everyone — Volunteer Recognition",
        "year": "2016",
        "description": (
            "Recognized for fundraising, photography, and community outreach "
            "during the Warmth for Everyone winter relief campaign."
        ),
        "image": "/highlights/ec_scars.jpg",
    },
    {
        "category": "leadership",
        "issuer": "SCARS FOUNDATION",
        "title": "Eid for Everyone — Volunteer Recognition",
        "year": "2016",
        "description": (
            "Recognized for volunteer outreach and community support during the "
            "Eid for Everyone social impact campaign."
        ),
        "image": "/certificates/cert_scars_eid.jpg",
    },
    {
        "category": "leadership",
        "issuer": "GREEN (#TEAMTREES)",
        "title": "Plant The Future — Campaign Participation",
        "year": "2019",
        "description": (
            "Certificate of participation for local environmental execution in "
            "the GREEN Plant The Future / #TeamTrees initiative."
        ),
        "image": "/certificates/cert_green_plant.jpg",
    },
    # --- Career & Workshops (4) ---
    {
        "category": "career",
        "issuer": "RYZE × BRAC UNIVERSITY OCSAR",
        "title": "AI Camp: Learning with AI",
        "year": "2025",
        "description": (
            "Completed the Learning with AI workshop powered by RYZE in collaboration "
            "with BRAC University's Office of Career Services & Alumni Relations."
        ),
        "image": "/certificates/cert_brac_ai_camp.png",
    },
    {
        "category": "career",
        "issuer": "GRAMEENPHONE ACADEMY",
        "title": "Ace the Aptitude Test",
        "year": "2026",
        "description": (
            "Certificate of Excellence in analytical reasoning, quantitative aptitude, "
            "and structured corporate assessment problem-solving."
        ),
        "image": "/certificates/cert_gp_aptitude.png",
    },
    {
        "category": "career",
        "issuer": "GRAMEENPHONE ACADEMY",
        "title": "Build ATS-Winning CV",
        "year": "2026",
        "description": (
            "Certificate of Excellence in executive resume structuring, impact framing, "
            "and modern talent screening best practices."
        ),
        "image": "/certificates/cert_gp_ats_cv.png",
    },
    {
        "category": "career",
        "issuer": "BRAC UNIVERSITY",
        "title": "Presentation Skills",
        "year": "2022",
        "description": (
            "Structured storytelling, executive communication, and confident "
            "delivery for technical and academic audiences."
        ),
        "image": "/certificates/cert_presentation_skills.jpg",
    },
]

HOBBIES_HEADER = {
    "kicker": "06 · BEYOND WORK",
    "title": "Photography, music, and the stories I unwind with.",
    "subtitle": (
        "The creative pursuits and favorite worlds that keep me grounded "
        "outside engineering — behind the lens, on six strings, and on screen."
    ),
    "entertainment_kicker": "03 / TV SERIES, GAMES & ANIME",
    "entertainment_title": "Series, open worlds, and anime on repeat.",
}

HOBBY_DOMAINS: list[dict] = [
    {
        "label": "PHOTOGRAPHY & VISUAL ARTS",
        "summary": (
            "Documentary and street photography shaped by years at Rajuk College "
            "Photography Club, Bangla Initiator, and international exhibition showcases."
        ),
        "tags": [
            "DSLR Photography",
            "Street & Documentary",
            "Adobe Lightroom",
            "Color Grading",
            "Exhibition Curation",
        ],
    },
    {
        "label": "MUSIC & AUDIO",
        "summary": (
            "Soundtracks for deep coding sessions, late-night edits, and Dhaka commutes — "
            "spanning Bangla rock, indie, film scores, and ambient lo-fi."
        ),
        "tags": [
            "Bangla Rock",
            "Alternative & Indie",
            "Film Soundtracks",
            "Lo-Fi & Chillhop",
            "Acoustic",
        ],
    },
]

HOBBY_TOP_THREES: list[dict] = [
    {
        "label": "TOP 3 TV SERIES",
        "icon": "tv",
        "items": [
            {"title": "How I Met Your Mother", "thumb": "/entertainment/tv_himym.jpg"},
            {"title": "The Big Bang Theory", "thumb": "/entertainment/tv_bbt.jpg"},
            {"title": "Ted Lasso", "thumb": "/entertainment/tv_ted_lasso.jpg"},
        ],
    },
    {
        "label": "TOP 3 GAMES",
        "icon": "gamepad-2",
        "items": [
            {"title": "The Witcher 3: Wild Hunt", "thumb": "/entertainment/game_witcher3.jpg"},
            {"title": "Assassin's Creed Series", "thumb": "/entertainment/game_assassins_creed.jpg"},
            {"title": "Far Cry Series", "thumb": "/entertainment/game_far_cry.jpg"},
        ],
    },
    {
        "label": "TOP 3 ANIME",
        "icon": "sparkles",
        "items": [
            {"title": "Code Geass: Lelouch of the Rebellion", "thumb": "/entertainment/anime_code_geass.jpg"},
            {"title": "Dr. STONE", "thumb": "/entertainment/anime_dr_stone.jpg"},
            {"title": "Jujutsu Kaisen", "thumb": "/entertainment/anime_jjk.jpg"},
        ],
    },
]

STEAM_PROFILE: dict[str, str] = {
    "label": "STEAM PROFILE",
    "handle": "@ahnafsaysheyy",
    "subtitle": "Library, achievements & playtime across PC titles",
    "url": "https://steamcommunity.com/id/ahnafsaysheyy/",
    "avatar": "/entertainment/steam_dp.jpg",
}

CURRENTLY_WATCHING: dict[str, str] = {
    "category": "CURRENTLY WATCHING · SERIES",
    "title": "Silo",
    "note": (
        "Dystopian sci-fi thriller — claustrophobic world-building, "
        "slow-burn mystery, and secrets buried deep underground."
    ),
    "thumb": "/entertainment/now_silo.jpg",
}

CURRENTLY_LISTENING: dict = {
    "category": "CURRENTLY LISTENING TO",
    "artists": [
        {
            "name": "Murtaza Qizilbash",
            "genre": "Indie & Acoustic",
            "thumb": "/entertainment/artist_murtuza.jpg",
        },
        {
            "name": "The Smiths",
            "genre": "Alternative & Indie Rock",
            "thumb": "/entertainment/artist_smiths.jpg",
        },
        {
            "name": "Arnob",
            "genre": "Bangla Indie & Folk Rock",
            "thumb": "/entertainment/artist_arnob.jpg",
        },
    ],
}

CURRENTLY_PLAYING: dict = {
    "category": "CURRENTLY PLAYING",
    "title": "Valorant & Story-Driven RPGs",
    "note": "Competitive tactical rounds with friends and immersive single-player worlds.",
    "thumb": "/entertainment/now_valorant.jpg",
    "valorant": {
        "title": "Valorant",
        "peak_rank": "Diamond 1",
        "most_played_agent": "Jett",
        "agent_thumb": "/entertainment/now_jett.jpg",
        "rank_icon": "/entertainment/rank_diamond1.png",
    },
}

PHOTOGRAPHY_SECTION = {
    "kicker": "01 / PHOTOGRAPHY",
    "title": "Framing stories across exhibitions, club leadership, and visual craft.",
    "card_kicker": "MY JOURNEY & PASSION",
    "card_years": "2013 – Present",
    "story": (
        "My photography journey started in 2013 when I got my first DSLR camera. What "
        "began as a hobby soon led to early recognition, including showcasing my work at "
        "the 2017 Scintilla Science Festival and winning 3rd place at the OBAC National "
        "Adventure Festival. Later, as Deputy Vice President of the Rajuk College "
        "Photography Club (RCPC), I helped organize the National Photography Competition "
        "and Exhibition (NPCE) for over 3,600 submissions and managed media outreach on "
        "Shadhin 92.4 FM.\n\n"
        "Alongside organizing national events, I kept focusing on documentary photography. "
        "Having my work exhibited internationally in Kolkata at Prayasam's \"Through My "
        "Eyes\" exhibition showed me how visual stories connect people across cultures. "
        "Whether capturing everyday life, quiet landscapes, or campus events, I use "
        "photography to tell honest stories with clean composition."
    ),
    "tags": [
        "EXHIBITOR",
        "DOCUMENTARY",
        "RCPC LEADERSHIP",
        "INTERNATIONAL",
        "NPCE COORDINATOR",
    ],
    "memories": [
        {
            "src": "/photography/award_obac.jpg",
            "title": "3rd Place — OBAC National Adventure Festival '17",
            "caption": "Award-winning print alongside the 3rd Place crest · Notre Dame College, Dhaka",
        },
        {
            "src": "/photography/award_kolkata.jpg",
            "title": "The Street Uncoiled — Dhaka & Kolkata Exhibition",
            "caption": "Featured among 15 Bangladeshi student photographers · Bangla Initiator × Prayasam",
        },
        {
            "src": "/photography/award_shadhin.jpg",
            "title": "Radio Shadhin 92.4 FM — Live Promotional Broadcast",
            "caption": "Representing Rajuk College Photography Club (RCPC) for NPCE 2019",
        },
    ],
    "shots": [
        {"src": "/photography/shot_01.jpg", "title": "Weightless Joy", "caption": "OBAC '17 3rd Place Award-Winning Frame · Dhaka"},
        {"src": "/photography/shot_02.jpg", "title": "Unconditional Bond", "caption": "Candid Moment on the Station Platform"},
        {"src": "/photography/shot_03.jpg", "title": "Platform 6519", "caption": "Waiting by the Bangladesh Railway Locomotive"},
        {"src": "/photography/shot_04.jpg", "title": "Quiet Companionship", "caption": "Afternoon Conversation in Honest Light"},
        {"src": "/photography/shot_05.jpg", "title": "Railside Cart", "caption": "Everyday Street Commerce Along the Tracks"},
        {"src": "/photography/shot_06.jpg", "title": "Focus & Craft", "caption": "Documentary Frame · Working Hands"},
        {"src": "/photography/shot_07.jpg", "title": "Street Cricket", "caption": "Sunlit Dhaka Alleyway & Gully Cricket"},
        {"src": "/photography/shot_08.jpg", "title": "Mother's Shelter", "caption": "Quiet Protection Amidst the Rush"},
        {"src": "/photography/shot_09.jpg", "title": "Tea Stall Pause", "caption": "Framed Through a Local Dhaka Tong"},
        {"src": "/photography/shot_10.jpg", "title": "Honest Smile", "caption": "Candid Portrait in Natural Daylight"},
        {"src": "/photography/shot_11.jpg", "title": "Morning Edition", "caption": "Young Newspaper Hawker · Railway Platform"},
    ],
}

MUSIC_SECTION = {
    "kicker": "02 / MUSIC",
    "title": "Six strings, stage lights, and learning to listen.",
    "card_kicker": "MY JOURNEY & PASSION",
    "card_years": "Since 2012",
    "story": (
        "My guitar journey started in 2012 as a quiet, personal hobby. In February "
        "2016 at Rajuk Uttara Model College, jamming with friends led to forming "
        "our band, Dystopia. Within weeks, we played on stage at Talent Show "
        "2k16, where I performed three acoustic songs with three different "
        "lineups in a single day. A month later, we switched to electric guitar for "
        "Borshoboron-1423 (Pahela Baishakh), followed by a spring dinner "
        "performance.\n\n"
        "Rehearsing between classes and playing live taught me essential "
        "lessons in timing, teamwork, and how to listen closely to others before "
        "making my own sound. That patience and collaborative mindset stayed "
        "with me, directly shaping my photography and everything I have done "
        "since."
    ),
    "tags": [
        "GUITARIST",
        "BAND · DYSTOPIA",
        "TALENT SHOW 2K16",
        "BORSHOBORON-1423",
        "ACOUSTIC & ELECTRIC",
    ],
    "frames": [
        {
            "src": "/music/01-talent-show-ensemble-2016-03-17.jpg",
            "title": "Talent Show 2k16 ensemble",
            "date": "17 March 2016",
            "alt": "Ahnaf Iqbal seated at the centre of a red-panjabi acoustic guitar ensemble on a blue stage at Talent Show 2k16.",
            "caption": "Seated acoustic ensemble at Rajuk Uttara Model College's Talent Show 2k16, 17 March 2016.",
        },
        {
            "src": "/music/02-acoustic-to-electric-diptych-2016.jpg",
            "title": "Acoustic to electric",
            "date": "March–April 2016",
            "alt": "Side-by-side portraits of Ahnaf Iqbal in a red panjabi: playing acoustic guitar at a microphone in March 2016, and electric guitar on stage in April 2016.",
            "caption": "Left: acoustic guitar at Talent Show 2k16, March 2016. Right: electric guitar at Borshoboron-1423, April 2016. Photo (right): Hasin Sadab Vor.",
        },
        {
            "src": "/music/03-borshoboron-full-band-2016-04-14.jpg",
            "title": "Borshoboron-1423 full band",
            "date": "14 April 2016",
            "alt": "Dystopia performing outdoors in red panjabi under a Borshoboron-1423 banner, Ahnaf Iqbal second from left on electric guitar.",
            "caption": "Dystopia at Rajuk Uttara Model College's Borshoboron-1423 (Pahela Baishakh) celebration, 14 April 2016. Photo: Mohammad Fasiul Abedin Khan.",
        },
        {
            "src": "/music/04-dinner-stage-ai-enhanced-2016-04-28.jpg",
            "title": "Thursday-night dinner performance",
            "date": "28 April 2016",
            "alt": "Wide view of a blue school auditorium stage with a \"Knowledge is Power\" podium, a singer in a sari at centre, and Ahnaf Iqbal in a purple polo playing a red electric guitar.",
            "caption": "On electric guitar at Rajuk Uttara Model College's Thursday-night dinner performance, 28 April 2016 — AI-enhanced version of the original stage photograph.",
        },
    ],
}

CONTACT = {
    "kicker": "08 · CONTACT",
    "headline_top": "Let's build",
    "headline_mid": "something",
    "headline_accent": "impactful.",
    "subtitle": (
        "Open to full-time engineering & R&D roles, AI systems research "
        "collaborations, and thoughtful technical conversations."
    ),
    "channels_badge": "DIRECT CHANNELS",
    "reply_note": "Typically replies in 72 hours",
    "form_footer": "Open to local & global opportunities",
    "form_endpoint": "https://formspree.io/f/mwlbqnbw",
    "cv_url": "/Md_Ahnaf_Iqbal_CV.pdf?v=2",
    "points": [
        {
            "label": "EMAIL",
            "badge": "Primary · Responds within 72h",
            "value": "ahnafiqbal15@gmail.com",
            "note": "Primary channel for full-time roles, R&D, and collaborations.",
            "href": "mailto:ahnafiqbal15@gmail.com",
            "icon": "mail",
            "tone": "email",
            "external": False,
        },
        {
            "label": "LINKEDIN",
            "badge": "",
            "value": "in/ahnaf-iqbal-anq",
            "note": "Experience, Unilever R&D impact, and credentials.",
            "href": "https://www.linkedin.com/in/ahnaf-iqbal-anq/",
            "icon": "linkedin",
            "tone": "linkedin",
            "external": True,
        },
        {
            "label": "GITHUB",
            "badge": "",
            "value": "@ahnaf-iqbal",
            "note": "AI systems research, WasteRefine, and ML systems.",
            "href": "https://github.com/ahnaf-iqbal",
            "icon": "github",
            "tone": "github",
            "external": True,
        },
    ],
}

FOOTER = {
    "kicker": "//  HAVE AN IDEA?",
    "headline_top": "Let's work",
    "headline_accent": "together.",
    "bio": (
        "Computer Science & Engineering graduate from BRAC University building "
        "computer vision research, corporate R&D, and robust AI systems."
    ),
    "navigate": [
        {"label": "Home", "href": "#home"},
        {"label": "Experience", "href": "#experience"},
        {"label": "Extracurricular", "href": "#extracurricular"},
        {"label": "Education", "href": "#education"},
        {"label": "Projects", "href": "#projects"},
        {"label": "Skills", "href": "#skills"},
        {"label": "Beyond Work", "href": "#hobbies"},
        {"label": "About", "href": "#about"},
        {"label": "Contact", "href": "#contact"},
    ],
    "reach_out": [
        {"label": "Email", "href": "mailto:ahnafiqbal15@gmail.com", "external": False},
        {
            "label": "LinkedIn",
            "href": "https://www.linkedin.com/in/ahnaf-iqbal-anq/",
            "external": True,
        },
        {
            "label": "GitHub",
            "href": "https://github.com/ahnaf-iqbal",
            "external": True,
        },
        {
            "label": "Steam",
            "href": "https://steamcommunity.com/id/ahnafsaysheyy/",
            "external": True,
        },
        {
            "label": "Resume / CV",
            "href": "/Md_Ahnaf_Iqbal_CV.pdf?v=2",
            "external": True,
        },
    ],
    "status_label": "Available for work",
    "location": "Dhaka, Bangladesh",
    "copyright": "© 2026 Md. Ahnaf Iqbal · Built with precision & clarity.",
    "credit": "Designed & engineered in Dhaka",
}
