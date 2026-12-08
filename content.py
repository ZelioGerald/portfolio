"""
content.py
-----------
Single source of truth for all portfolio copy/data.

This is a Python-first portfolio: instead of hard-coding text into HTML,
every section of the site is described as plain Python data structures
here. app.py reads this module and hands it to the Jinja2 templates.
Editing the portfolio (new project, new skill, updated bio) means
editing this file only.
"""

# ---------------------------------------------------------------------------
# PHASE 1 — Foundation
# ---------------------------------------------------------------------------

SITE = {
    "title": "Zelio Gerald Njunchop — AI/ML Engineer",
    "name": "Zelio Gerald Njunchop",
    "role": "AI / ML Engineer & Software Developer",
    "tagline": "AI/ML Engineer specializing in Python, Computer Vision & Deep Learning",
    "location": "Bonaberi, Douala, Cameroon",
}

HERO = {
    "greeting": "Hi, I'm Zelio Gerald Njunchop",
    "roles": [
        "AI / ML Engineer",
        "Computer Vision Engineer",
        "Python Developer",
        "Instructor & Mentor",
    ],
    "headline": "AI/ML Engineer specializing in Python, Computer Vision & Deep Learning",
    "subheadline": (
        "I build practical, real-world machine learning systems — from deep-learning "
        "models trained with transfer learning to the web apps that put them in front "
        "of real users. My flagship project, a Plant Disease Detection System, "
        "diagnoses crop disease from a single leaf photo at 92.78% accuracy."
    ),
    "cta_primary": {"label": "View Flagship Project", "href": "#flagship"},
    "cta_secondary": {"label": "Download CV", "href": "/resume"},
}

ABOUT = {
    "bio": (
        "I'm a software developer and instructor based in Douala, Cameroon, with a "
        "primary focus on AI/ML and computer vision, backed by a broader background "
        "in web and desktop development. I'm currently completing a degree in Software "
        "Engineering at the University Institute of the Tropics (IUGET), and I teach "
        "programming fundamentals and mentor interns through a coding bootcamp.\n\n"
        "My core interest is applying supervised learning and transfer learning to "
        "problems that matter outside of a notebook — like helping farmers catch crop "
        "disease early. I enjoy taking a model from a training script all the way to a "
        "deployed web app that anyone can use."
    ),
    "highlights": [
        "Built a MobileNetV2 transfer-learning model for plant disease diagnosis, "
        "reaching 92.78% accuracy on bean & groundnut leaf images.",
        "Instructor/Trainer teaching Python, HTML, CSS & JavaScript to bootcamp "
        "students and mentoring interns on project-based learning.",
        "Organising team member for CodeConnect, CodingHQ's annual end-of-year "
        "conference, two years running (2025 & 2026) in Douala.",
        "Strong foundation in algorithms, problem-solving, and computer science "
        "fundamentals from HND + Software Engineering degree coursework.",
    ],
}

# Section A — AI/ML Skills Stack
SKILLS = [
    {
        "category": "Languages",
        "icon": "💻",
        "items": ["Python", "JavaScript", "PHP", "C", "C++", "C#"],
    },
    {
        "category": "ML / Deep Learning",
        "icon": "🧠",
        "items": ["TensorFlow", "Keras", "Transfer Learning", "CNNs",
                   "Supervised Learning"],
    },
    {
        "category": "Computer Vision",
        "icon": "👁",
        "items": ["OpenCV", "Image Augmentation", "MobileNetV2"],
    },
    {
        "category": "Data & Tooling",
        "icon": "📊",
        "items": ["Pandas", "NumPy", "Scikit-learn", "Jupyter"],
    },
    {
        "category": "Deployment & Web",
        "icon": "🚀",
        "items": ["Flask", "Streamlit", "Gradio", "FastAPI", "Laravel"],
    },
    {
        "category": "Other Tools",
        "icon": "🛠",
        "items": ["Git & GitHub", "VS Code", "StarUML", "Arduino", "Proteus"],
    },
]

CONTACT = {
    "email": "zeliogerald88@gmail.com",
    "phone": "+237 671 070 958",
    "github": "https://github.com/ZelioGerald",
    "linkedin": "https://linkedin.com/in/zelio-gerald-b07439389",
    "location": "Bonaberi, Douala, Cameroon",
    "resume_path": "/resume",
}

# ---------------------------------------------------------------------------
# PHASE 2 — Flagship Project
# ---------------------------------------------------------------------------

FLAGSHIP_PROJECT = {
    "id": "flagship",
    "name": "Plant Disease Detection System",
    "tagline": "Diagnosing bean & groundnut leaf disease from a photo, at 92.78% accuracy.",
    "problem": (
        "Crop disease is one of the biggest threats to smallholder farmers' yields and "
        "food security, especially where access to agricultural extension officers or "
        "lab diagnostics is limited. Bean and groundnut crops are staple foods across "
        "Cameroon and much of Sub-Saharan Africa, and by the time disease symptoms are "
        "visually obvious to the untrained eye, it's often too late to save the "
        "harvest. A fast, low-cost, photo-based diagnosis tool puts early detection in "
        "the hands of the people who need it most — the farmers themselves."
    ),
    "approach": "Supervised Learning via Transfer Learning",
    "base_model": "MobileNetV2 (pretrained on ImageNet)",
    "accuracy": "92.78%",
    "dataset": (
        "A labelled image dataset of bean and groundnut leaves, split across healthy "
        "and multiple disease classes, assembled and curated for this project."
    ),
    "tech_stack": ["Python", "TensorFlow", "Keras", "MobileNetV2", "Flask", "OpenCV"],
    "pipeline": [
        {
            "step": "Data collection & preprocessing",
            "detail": (
                "Collected bean & groundnut leaf images, then resized, normalized, "
                "and augmented them (rotation, flips, zoom, brightness shifts) to "
                "improve generalization and reduce overfitting on a limited dataset."
            ),
        },
        {
            "step": "Transfer learning setup",
            "detail": (
                "Loaded MobileNetV2 pretrained on ImageNet, froze the convolutional "
                "base, and attached a custom classification head. Later fine-tuned "
                "the top layers of the base model at a lower learning rate to adapt "
                "the pretrained features to leaf imagery specifically."
            ),
        },
        {
            "step": "Training & validation",
            "detail": (
                "Trained with a held-out validation split, using early stopping and "
                "learning-rate scheduling to avoid overfitting given the dataset size."
            ),
        },
        {
            "step": "Evaluation",
            "detail": (
                "Evaluated with accuracy, precision/recall per class, and a confusion "
                "matrix to understand which disease classes were most often confused "
                "with one another — reaching 92.78% overall accuracy."
            ),
        },
        {
            "step": "Deployment",
            "detail": (
                "Wrapped the trained model in a Flask web app: a user uploads a leaf "
                "photo and receives a predicted disease class with a confidence score."
            ),
        },
    ],
    "challenges": [
        {
            "challenge": "Limited, imbalanced dataset",
            "solution": (
                "Addressed with aggressive data augmentation and transfer learning, "
                "so the model leverages ImageNet-pretrained features instead of "
                "needing to learn low-level visual features from scratch."
            ),
        },
        {
            "challenge": "Overfitting on a small number of classes",
            "solution": (
                "Used a frozen base + light classification head first, then only "
                "fine-tuned a handful of top layers with a low learning rate and "
                "early stopping once validation accuracy plateaued."
            ),
        },
        {
            "challenge": "Visually similar disease symptoms",
            "solution": (
                "Reviewed the confusion matrix to spot which disease pairs were most "
                "confused, then targeted additional augmented examples of those "
                "specific classes."
            ),
        },
    ],
    "results_note": (
        "Final model reaches 92.78% test accuracy diagnosing bean & groundnut leaf "
        "disease classes, deployed behind a simple upload-a-photo Flask interface."
    ),
    "demo_name": "PhytoGuard",
    "demo_tagline": "Detect Early. Protect Better. Grow Stronger.",
    "demo_url": "https://bit.ly/PHYTOGUARD",
    "repo_url": "https://github.com/ZelioGerald",  # TODO: replace with exact repo link
    "image": "/static/img/flagship-cover.jpg",
}

# ---------------------------------------------------------------------------
# PHASE 3 — Secondary Projects
# ---------------------------------------------------------------------------
# Ordered AI-first, then general dev projects kept brief per the README's
# "If any project is NOT AI-related, keep it brief and lower on the page."

SECONDARY_PROJECTS = [
    {
        "name": "Simple Chatbot",
        "icon": "💬",
        "description": "A conversational assistant application.",
        "problem": (
            "Explored conversational AI fundamentals by building a rule/NLP-driven "
            "chatbot capable of holding a basic back-and-forth conversation."
        ),
        "tech_stack": ["Python"],
        "demo_url": None,
        "repo_url": "https://github.com/ZelioGerald",
        "key_challenge": "Handling varied user phrasing with a lightweight, "
                          "non-LLM conversational pipeline.",
        "is_ai": True,
        "image": "/static/img/simple-chatbot.jpg",
    },
    {
        "name": "Real-Time Document Editor",
        "icon": "📝",
        "description": "Collaborative live document editing (in progress).",
        "problem": "Enable multiple users to edit the same document simultaneously, in real time.",
        "tech_stack": ["JavaScript", "Python"],
        "demo_url": None,
        "repo_url": "https://github.com/ZelioGerald",
        "key_challenge": "Syncing concurrent edits across clients without conflicts.",
        "is_ai": False,
        "image": "/static/img/real-time-document-editor.jpg",
    },
    {
        "name": "Online Music Library",
        "icon": "🎵",
        "description": "A web application for browsing and managing music.",
        "problem": "Give users a simple interface to browse, organize and manage a music collection online.",
        "tech_stack": ["PHP", "JavaScript", "HTML", "CSS"],
        "demo_url": None,
        "repo_url": "https://github.com/ZelioGerald",
        "key_challenge": "Structuring a clean, browsable library experience.",
        "is_ai": False,
        "image": "/static/img/online-music-library.jpg",
    },
    {
        "name": "Restaurant Point-of-Sale System",
        "icon": "🧾",
        "description": "A POS system built in both C# (.NET) and PHP.",
        "problem": "Help small restaurants manage orders, billing and sales tracking.",
        "tech_stack": ["C# (.NET)", "PHP"],
        "demo_url": None,
        "repo_url": "https://github.com/ZelioGerald",
        "key_challenge": "Implementing the same core system twice across two very "
                          "different stacks (desktop vs. web).",
        "is_ai": False,
        "image": "/static/img/restaurant-point-of-sale-system.jpg",
    },
    {
        "name": "Calculator & Notification System",
        "icon": "🧮",
        "description": "Desktop utility applications.",
        "problem": "Practical desktop utilities for calculation and system notifications.",
        "tech_stack": ["C#"],
        "demo_url": None,
        "repo_url": "https://github.com/ZelioGerald",
        "key_challenge": "Clean, responsive desktop UI with .NET.",
        "is_ai": False,
        "image": "/static/img/calculator-and-notification-system.jpg",
    },
]

EXPERIENCE = [
    {
        "role": "Instructor / Trainer",
        "org": "Coding Bootcamp & Internship Program",
        "period": "2025 – 2026 Academic Year",
        "bullets": [
            "Teach programming fundamentals (HTML, CSS, JavaScript, Python) to "
            "beginners, guiding them from basics to their first projects.",
            "Mentor interns through hands-on, project-based learning.",
        ],
    },
    {
        "role": "Private Tutor",
        "org": "Mathematics & Programming",
        "period": "Ongoing",
        "bullets": [
            "Deliver private classes in Mathematics and introductory programming "
            "(HTML, CSS, JavaScript, Python) to students of varying levels.",
        ],
    },
    {
        "role": "Member & Event Organiser",
        "org": "CodingHQ",
        "period": "2025 – 2026",
        "bullets": [
            "Active member of the CodingHQ developer community, and part of the "
            "organising team for CodeConnect, CodingHQ's annual end-of-year "
            "conference, two years running.",
            "CodeConnect 2025 — organising team member (29 Nov 2025, Krystal "
            "Palace, Akwa, Douala).",
            "CodeConnect 2026 — organising team member for the main conference "
            "day, themed “Engineering Done Right” (28 Nov 2026, Krystal "
            "Palace, Akwa, Douala), plus a second networking day at Black & "
            "White, Bonanjo (29 Nov 2026).",
        ],
        "gallery": [
            {
                "image": "/static/img/codeconnect-2026-venue.jpg",
                "caption": "CodeConnect 2026, Day 1 — main conference day at "
                           "Krystal Palace, Akwa, Douala (28 Nov 2026).",
            },
            {
                "image": "/static/img/codeconnect-2026.jpg",
                "caption": "CodeConnect 2026, Day 2 — networking day at Black & "
                           "White, Bonanjo (29 Nov 2026).",
            },
        ],
    },
    {
        "role": "Software Development Intern",
        "org": "PEFSCOM",
        "period": "2-Month Internship",
        "bullets": [
            "Desktop application development and website development using PHP.",
            "Mobile application basics and Arduino hardware projects.",
        ],
    },
    {
        "role": "ICT Intern",
        "org": "Laurate Business College",
        "period": "2-Month Internship",
        "bullets": [
            "Word processing, operating-system and internet basics.",
        ],
    },
]

EDUCATION = [
    {
        "program": "DEGREE in Software Engineering",
        "school": "University Institute Of The Tropics (IUGET), Douala",
        "period": "2025–2026",
    },
    {
        "program": "HND in Software Engineering",
        "school": "University Institute Of The Tropics (IUGET), Douala",
        "period": "2024–2025",
    },
    {
        "program": "GCE OL/AL",
        "school": "GBHS Nyalla",
        "period": "",
    },
]
