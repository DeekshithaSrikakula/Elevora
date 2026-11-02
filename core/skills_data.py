"""
ELEVORA - Skills Taxonomy & Learning Knowledge Base
Rich domain taxonomy for fresh graduates, including curated free resources,
official documentation, exercises, and mini-project ideas.
"""

SKILLS_TAXONOMY = {
    # 1. Programming Languages
    "python": {
        "category": "Programming Languages",
        "level": "Core",
        "description": "High-level programming language widely used in AI, web development, data science, and automation.",
        "docs": "https://docs.python.org/3/tutorial/",
        "free_tutorials": ["Corey Schafer Python Series (YouTube)", "freeCodeCamp Python 4-Hour Course"],
        "practice": "LeetCode Easy/Medium problems, HackerRank Python 30-Day Track",
        "project_idea": "Build a CLI expense manager or automated web scraper with BeautifulSoup."
    },
    "java": {
        "category": "Programming Languages",
        "level": "Core",
        "description": "Object-oriented, class-based programming language used in enterprise applications and Android.",
        "docs": "https://dev.java/learn/",
        "free_tutorials": ["Java Programming by University of Helsinki (MOOC.fi)", "Telusko Java Series"],
        "practice": "GeeksforGeeks Java Practice, HackerRank Java Track",
        "project_idea": "Create an Object-Oriented Banking Management System with file persistence."
    },
    "c++": {
        "category": "Programming Languages",
        "level": "Core",
        "description": "High-performance language widely used in competitive programming, game development, and systems.",
        "docs": "https://en.cppreference.com/w/",
        "free_tutorials": ["learncpp.com (Comprehensive Guide)", "freeCodeCamp C++ Full Course"],
        "practice": "Codeforces Div 3 contests, LeetCode Data Structures track",
        "project_idea": "Implement custom STL container classes (Vector, Map, LinkedList) from scratch."
    },
    "javascript": {
        "category": "Programming Languages",
        "level": "Core",
        "description": "The language of the modern web, enabling interactive client-side and server-side applications.",
        "docs": "https://developer.mozilla.org/en-US/docs/Web/JavaScript",
        "free_tutorials": ["javascript.info (The Modern JavaScript Tutorial)", "freeCodeCamp JavaScript Algorithms"],
        "practice": "Codewars JS Katas, 30 Days of JavaScript (GitHub)",
        "project_idea": "Build an interactive Kanban task board with local storage persistence."
    },
    "typescript": {
        "category": "Programming Languages",
        "level": "Advanced",
        "description": "Typed superset of JavaScript that compiles to plain JavaScript for robust large-scale applications.",
        "docs": "https://www.typescriptlang.org/docs/",
        "free_tutorials": ["TypeScript Handbook", "Traversy Media TypeScript Crash Course"],
        "practice": "Type-Challenges repository, Exercism TypeScript Track",
        "project_idea": "Refactor a plain JavaScript CRUD app to fully type-safe TypeScript with interfaces."
    },

    # 2. Web Development
    "html": {
        "category": "Web Development",
        "level": "Core",
        "description": "Standard markup language for documents designed to be displayed in a web browser.",
        "docs": "https://developer.mozilla.org/en-US/docs/Web/HTML",
        "free_tutorials": ["MDN Web Docs HTML Basics", "W3Schools HTML5"],
        "practice": "Build accessible semantic page layouts without CSS",
        "project_idea": "Design an accessible, SEO-friendly personal portfolio markup structure."
    },
    "css": {
        "category": "Web Development",
        "level": "Core",
        "description": "Style sheet language used for specifying the presentation and layout of web documents.",
        "docs": "https://developer.mozilla.org/en-US/docs/Web/CSS",
        "free_tutorials": ["Kevin Powell YouTube Channel", "Flexbox Froggy & Grid Garden interactive games"],
        "practice": "Recreate popular landing pages using CSS Flexbox and Grid without frameworks",
        "project_idea": "Create a responsive, multi-page tech conference landing page."
    },
    "react": {
        "category": "Web Development",
        "level": "Core",
        "description": "Declarative component-based JavaScript library for building modern user interfaces.",
        "docs": "https://react.dev/learn",
        "free_tutorials": ["React.dev Official Interactive Tutorials", "Scrimba React 18 Course"],
        "practice": "Build reusable stateful components with hooks (useState, useEffect, useReducer)",
        "project_idea": "Develop a real-time Weather Forecast dashboard with API integration and search filters."
    },
    "node.js": {
        "category": "Web Development",
        "level": "Core",
        "description": "Asynchronous event-driven JavaScript runtime built on Chrome's V8 engine.",
        "docs": "https://nodejs.org/en/learn",
        "free_tutorials": ["The Odin Project (NodeJS Path)", "freeCodeCamp Node.js Crash Course"],
        "practice": "Build asynchronous file handling, streaming, and HTTP micro-servers",
        "project_idea": "Construct a RESTful API server with routing, middleware, and request validation."
    },
    "express": {
        "category": "Web Development",
        "level": "Core",
        "description": "Fast, unopinionated, minimalist web framework for Node.js.",
        "docs": "https://expressjs.com/",
        "free_tutorials": ["MDN Express Web Framework Guide", "Net Ninja Express Tutorial"],
        "practice": "Implement custom middleware for authentication and logging",
        "project_idea": "Build a secure user authentication & product management REST API with JWT tokens."
    },
    "flask": {
        "category": "Web Development",
        "level": "Core",
        "description": "Lightweight WSGI web application framework in Python.",
        "docs": "https://flask.palletsprojects.com/",
        "free_tutorials": ["Miguel Grinberg Flask Mega-Tutorial", "freeCodeCamp Flask for Beginners"],
        "practice": "Build dynamic Jinja template views and REST endpoints with SQLite",
        "project_idea": "Build a student course registration portal with session-based login."
    },
    "fastapi": {
        "category": "Web Development",
        "level": "Advanced",
        "description": "Modern, fast (high-performance) web framework for building APIs with Python 3.8+ and Pydantic.",
        "docs": "https://fastapi.tiangolo.com/tutorial/",
        "free_tutorials": ["FastAPI Official Docs & Tutorial", "Amigoscode FastAPI Crash Course"],
        "practice": "Create type-annotated request schemas and automatic Swagger UI documentation",
        "project_idea": "Create an AI Model inference API that serves prediction endpoints with rate limiting."
    },
    "django": {
        "category": "Web Development",
        "level": "Core",
        "description": "High-level Python web framework that encourages rapid development and clean, pragmatic design.",
        "docs": "https://docs.djangoproject.com/en/stable/intro/tutorial01/",
        "free_tutorials": ["Django Girls Tutorial", "Dennis Ivy Django Full Course"],
        "practice": "Build models, migrations, views, and Django Admin configurations",
        "project_idea": "Develop a job board application with applicant tracking and admin dashboards."
    },

    # 3. Databases & Data Engineering
    "sql": {
        "category": "Databases",
        "level": "Core",
        "description": "Standard language for storing, manipulating and retrieving data in relational databases.",
        "docs": "https://mode.com/sql-tutorial/",
        "free_tutorials": ["SQLBolt Interactive Lessons", "Mode Analytics SQL Tutorial"],
        "practice": "LeetCode 50 SQL Study Plan, HackerRank SQL Gold Badge",
        "project_idea": "Write complex analytical SQL queries with JOINs, GROUP BY, and Window Functions (ROW_NUMBER, RANK)."
    },
    "postgresql": {
        "category": "Databases",
        "level": "Core",
        "description": "Powerful, open source object-relational database system with proven architecture and reliability.",
        "docs": "https://www.postgresql.org/docs/",
        "free_tutorials": ["PostgreSQL Tutorial (postgresqltutorial.com)", "Hussein Nasser Database Fundamentals"],
        "practice": "Index optimization, EXPLAIN ANALYZE queries, ACID transactions",
        "project_idea": "Design an e-commerce normalized schema with foreign keys, indexes, and stored procedures."
    },
    "mongodb": {
        "category": "Databases",
        "level": "Core",
        "description": "Document-oriented NoSQL database used for high volume data storage and flexible JSON schemas.",
        "docs": "https://www.mongodb.com/docs/",
        "free_tutorials": ["MongoDB University Free Courses", "freeCodeCamp MongoDB Crash Course"],
        "practice": "Aggregation pipelines, indexing, CRUD operators in PyMongo/Mongoose",
        "project_idea": "Develop a blogging CMS with flexible tag metadata and aggregation pipelines."
    },

    # 4. Data Science, Machine Learning & AI
    "machine learning": {
        "category": "AI & Data Science",
        "level": "Core",
        "description": "Field of study that gives computers the ability to learn without being explicitly programmed.",
        "docs": "https://scikit-learn.org/stable/user_guide.html",
        "free_tutorials": ["Andrew Ng Machine Learning Specialization (Coursera audit)", "StatQuest with Josh Starmer"],
        "practice": "Kaggle Getting Started Competitions (Titanic, Housing Prices)",
        "project_idea": "Predict student placement probability based on academic and project scores using Random Forest."
    },
    "deep learning": {
        "category": "AI & Data Science",
        "level": "Advanced",
        "description": "Subset of machine learning based on artificial neural networks with representation learning.",
        "docs": "https://www.deeplearningbook.org/",
        "free_tutorials": ["fast.ai Practical Deep Learning for Coders", "3Blue1Brown Neural Networks Series"],
        "practice": "Implement CNNs for image classification and LSTMs for text sequence generation",
        "project_idea": "Build a chest X-ray abnormality classifier using transfer learning (ResNet)."
    },
    "pandas": {
        "category": "AI & Data Science",
        "level": "Core",
        "description": "Fast, powerful, flexible and easy-to-use open-source data analysis and manipulation tool.",
        "docs": "https://pandas.pydata.org/docs/user_guide/index.html",
        "free_tutorials": ["10 Minutes to Pandas", "Keith Galli Pandas Tutorial"],
        "practice": "Cleaning messy CSV datasets, handling missing values, pivoting and grouping",
        "project_idea": "Analyze and visualize global tech compensation trends from a raw Kaggle dataset."
    },
    "numpy": {
        "category": "AI & Data Science",
        "level": "Core",
        "description": "The fundamental package for scientific computing with Python, featuring multi-dimensional arrays.",
        "docs": "https://numpy.org/doc/stable/user/absolute_beginners.html",
        "free_tutorials": ["NumPy Quickstart Guide", "freeCodeCamp NumPy Full Course"],
        "practice": "Vectorized operations, broadcasting, matrix multiplications without loops",
        "project_idea": "Implement a Neural Network forward and backward propagation pass from scratch using NumPy only."
    },
    "nlp": {
        "category": "AI & Data Science",
        "level": "Advanced",
        "description": "Natural Language Processing enables computers to understand, interpret, and manipulate human language.",
        "docs": "https://spacy.io/usage/spacy-101",
        "free_tutorials": ["Hugging Face NLP Course (Free)", "Stanford CS224N Lectures on YouTube"],
        "practice": "Tokenization, lemmatization, named entity recognition (NER), sentiment analysis",
        "project_idea": "Build a sentiment analyzer and key takeaway extractor for customer reviews."
    },
    "computer vision": {
        "category": "AI & Data Science",
        "level": "Advanced",
        "description": "Interdisciplinary field that deals with how computers can gain high-level understanding from digital images or videos.",
        "docs": "https://docs.opencv.org/4.x/d9/df8/tutorial_root.html",
        "free_tutorials": ["OpenCV Python Tutorials", "Murtaza's Workshop Computer Vision"],
        "practice": "Image thresholding, edge detection, contour mapping, object tracking",
        "project_idea": "Build a real-time hand-gesture volume controller using OpenCV and MediaPipe."
    },

    # 5. Cloud, DevOps & Tools
    "git": {
        "category": "Tools & DevOps",
        "level": "Core",
        "description": "Distributed version control system to track changes in source code during software development.",
        "docs": "https://git-scm.com/doc",
        "free_tutorials": ["Git Immersion (Interactive)", "Atlassian Git Tutorials"],
        "practice": "Branching, merging, rebasing, resolving merge conflicts, git stash",
        "project_idea": "Maintain a multi-branch repository with feature branches, Pull Requests, and release tags."
    },
    "docker": {
        "category": "Tools & DevOps",
        "level": "Core",
        "description": "Platform for developing, shipping, and running applications inside lightweight, isolated containers.",
        "docs": "https://docs.docker.com/get-started/",
        "free_tutorials": ["Docker Curriculum (docker-curriculum.com)", "TechWorld with Nana Docker Course"],
        "practice": "Write multi-stage Dockerfiles, build optimized images, use docker-compose",
        "project_idea": "Containerize a full-stack Streamlit/Flask + SQLite application with docker-compose."
    },
    "aws": {
        "category": "Cloud & DevOps",
        "level": "Advanced",
        "description": "Amazon Web Services cloud platform offering compute, storage, databases, and machine learning services.",
        "docs": "https://aws.amazon.com/getting-started/",
        "free_tutorials": ["freeCodeCamp AWS Cloud Practitioner Training", "AWS Skill Builder Free Tier"],
        "practice": "Deploy a static website on S3, host a web service on EC2, configure Security Groups",
        "project_idea": "Host a secure web API on AWS EC2 behind an Application Load Balancer with SSL."
    },
    "linux": {
        "category": "Tools & DevOps",
        "level": "Core",
        "description": "Open-source Unix-like operating system kernel used on almost all production servers.",
        "docs": "https://linuxjourney.com/",
        "free_tutorials": ["Linux Journey (Interactive Modules)", "OverTheWire: Bandit Wargame"],
        "practice": "Shell navigation, permissions (chmod/chown), process monitoring (top/ps), cron jobs",
        "project_idea": "Write a bash automation script that backups database files and rotates logs daily."
    },

    # 6. Soft Skills & Professional Competencies
    "problem solving": {
        "category": "Professional Skills",
        "level": "Core",
        "description": "Ability to analyze complex challenges, break them down, and devise scalable algorithmic solutions.",
        "docs": "https://en.wikipedia.org/wiki/Problem_solving",
        "free_tutorials": ["Grokking the Coding Interview patterns", "MIT 6.006 Introduction to Algorithms"],
        "practice": "Daily practice of algorithmic patterns (Two Pointers, Sliding Window, DFS/BFS)",
        "project_idea": "Document written post-mortems of 10 complex bugs solved during project development."
    },
    "communication": {
        "category": "Professional Skills",
        "level": "Core",
        "description": "Clearly articulating technical ideas, architecture decisions, and project updates to team members.",
        "docs": "https://www.mindtools.com/page/communication-skills",
        "free_tutorials": ["Harvard Business Review communication articles", "Toastmasters international resources"],
        "practice": "Present technical project architecture to peers without using jargon",
        "project_idea": "Write clear README documentation and architecture decision records (ADRs) for your GitHub projects."
    },
    "teamwork": {
        "category": "Professional Skills",
        "level": "Core",
        "description": "Collaborating effectively within cross-functional teams, conducting code reviews, and mentoring.",
        "docs": "https://www.atlassian.com/team-playbook",
        "free_tutorials": ["Atlassian Team Playbook", "Agile Alliance Principles"],
        "practice": "Participate in open source pull request reviews on GitHub",
        "project_idea": "Contribute a bug fix or documentation enhancement to an open-source GitHub project."
    }
}

# Synonyms and alias mappings for flexible matching
SKILL_ALIASES = {
    "py": "python",
    "python3": "python",
    "js": "javascript",
    "ts": "typescript",
    "cpp": "c++",
    "c plus plus": "c++",
    "reactjs": "react",
    "react.js": "react",
    "nodejs": "node.js",
    "node": "node.js",
    "expressjs": "express",
    "fast api": "fastapi",
    "postgres": "postgresql",
    "mongo": "mongodb",
    "ml": "machine learning",
    "dl": "deep learning",
    "ai": "machine learning",
    "artificial intelligence": "machine learning",
    "natural language processing": "nlp",
    "cv": "computer vision",
    "git/github": "git",
    "github": "git",
    "amazon web services": "aws",
    "bash": "linux"
}

def normalize_skill(skill_name: str) -> str:
    """Normalizes a skill name to standard taxonomy key."""
    cleaned = skill_name.lower().strip()
    return SKILL_ALIASES.get(cleaned, cleaned)
