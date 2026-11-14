"""
seed_data.py
────────────
Comprehensive, enterprise-grade seed dataset for TalentForge AI application.
Provides rich demo data for testing matching algorithms, real-time RAG/CAG evaluation,
skills gap analysis, HR search, filters, course recommendations, and employee profiles.
"""

# ══════════════════════════════════════════════════════════════════════════════
# 1. DEFAULT EMPLOYEES (10 Diverse Engineering & Management Users)
# ══════════════════════════════════════════════════════════════════════════════

DEFAULT_EMPLOYEES = [
    {
        "employee_id": "E001",
        "name": "Rahul Shah",
        "email": "rahul@aionboarding.com",
        "role": "EMPLOYEE",
        "skills": [
            "React", "Node.js", "GenAI", "REST API", "Git", "Python",
            "Java", "FastAPI", "SQL", "ML", "AI", "PyTorch"
        ],
        "experience": 2.5,
        "status": "Bench",
        "designation": "Full Stack & AI Developer",
        "department": "Digital Innovation",
        "password": "$2b$12$yyvuREXeWgRdSqPDOA/IdO4pANMXSZC5pGlokr54/jUVqocQsuyv."  # "rahul123"
    },
    {
        "employee_id": "E002",
        "name": "Anita Verma",
        "email": "anita@aionboarding.com",
        "role": "EMPLOYEE",
        "skills": ["Java", "Spring Boot", "AWS", "Kafka", "Microservices", "SQL", "Docker"],
        "experience": 5.5,
        "status": "Allocated",
        "designation": "Lead Backend Architect",
        "department": "Enterprise Solutions",
        "password": "$2b$12$nGH1obTvrCT1iwLfEys6YO988EnZ9dFbWVZlmQ1gUXxemMrgHso3u"  # "anita123"
    },
    {
        "employee_id": "E003",
        "name": "Priya Nair",
        "email": "priya@aionboarding.com",
        "role": "EMPLOYEE",
        "skills": ["Python", "FastAPI", "GenAI", "LangChain", "SQL", "ML", "PyTorch", "Docker"],
        "experience": 3.5,
        "status": "Bench",
        "designation": "AI/ML & NLP Engineer",
        "department": "AI Research Lab",
        "password": "$2b$12$9HvfzTyvYZYTDTTbL2BjqO7QiD/V08uE9s8VSvJoNLGZihPMrL1te"  # "e003123"
    },
    {
        "employee_id": "E004",
        "name": "Vikram Joshi",
        "email": "vikram@aionboarding.com",
        "role": "EMPLOYEE",
        "skills": ["AWS", "Docker", "Kubernetes", "Terraform", "Linux", "Git", "Python", "CI/CD"],
        "experience": 6.0,
        "status": "Bench",
        "designation": "Cloud & DevOps Architect",
        "department": "Cloud & Infrastructure",
        "password": "$2b$12$9rT5YfkiG3zMzdVIr/j1ROqlKIa64sYgd6Q2AQ7sQy8egyBBWgqbG"  # "e004123"
    },
    {
        "employee_id": "E005",
        "name": "Sneha Patil",
        "email": "sneha@aionboarding.com",
        "role": "EMPLOYEE",
        "skills": ["Python", "SQL", "Power BI", "PostgreSQL", "Tableau", "Data Modeling", "ETL"],
        "experience": 3.0,
        "status": "Bench",
        "designation": "Data Analytics & BI Engineer",
        "department": "Data Analytics",
        "password": "$2b$12$kRMiw5H.XJF/o1ufr1AZE.L5.70UULf8Q0vO1.7ds23bNARcPCQru"  # "e005123"
    },
    {
        "employee_id": "E006",
        "name": "Arjun Mehta",
        "email": "arjun@aionboarding.com",
        "role": "EMPLOYEE",
        "skills": ["React", "TypeScript", "Node.js", "REST API", "Docker", "GraphQL", "MongoDB"],
        "experience": 4.5,
        "status": "Allocated",
        "designation": "Senior Full Stack Engineer",
        "department": "Digital Platforms",
        "password": "$2b$12$cueAvFR425qSBnrIGhjPheKIa0yEKfm902Jrzj4jXTjfFmvSYIf5a"  # "e006123"
    },
    {
        "employee_id": "E007",
        "name": "Ritu Sharma",
        "email": "ritu@aionboarding.com",
        "role": "EMPLOYEE",
        "skills": ["Python", "Linux", "SIEM", "Cybersecurity", "Docker", "REST API", "Elasticsearch"],
        "experience": 4.0,
        "status": "Bench",
        "designation": "Cyber Threat Analyst",
        "department": "Information Security",
        "password": "$2b$12$9Z/ShVb/OyAOVMo7ti8QGe/0w0eHKKTBr38CeliKlrfQOpF1DcjkW"  # "e007123"
    },
    {
        "employee_id": "E008",
        "name": "David Chen",
        "email": "david@aionboarding.com",
        "role": "EMPLOYEE",
        "skills": ["Java", "Spring Boot", "Kafka", "AWS", "Docker", "Redis", "IoT"],
        "experience": 5.0,
        "status": "Bench",
        "designation": "IoT & Distributed Systems Engineer",
        "department": "Industrial IoT",
        "password": "$2b$12$cad8OlATOk1WYrbafHiOLetrS6jbfQhLGQ5OY6zjHh.Z3Lg4TNReW"  # "e008123"
    },
    {
        "employee_id": "HR001",
        "name": "Siddharth Rao (HR Director)",
        "email": "hr@aionboarding.com",
        "role": "HR",
        "skills": ["Technical Talent Allocation", "Workforce Planning", "Bench Management", "Performance Analytics"],
        "experience": 8.0,
        "status": "Active",
        "designation": "Director of Talent Allocation",
        "department": "Human Resources",
        "password": "$2b$12$dgZy8yWTZ3V2Lc7sgjtPYuUycW1YowY5420ms/y3GJsNcZ.8w1F0u"  # "hr123"
    },
    {
        "employee_id": "ADMIN001",
        "name": "System Administrator",
        "email": "admin@aionboarding.com",
        "role": "ADMIN",
        "skills": ["Platform Security", "User Governance", "Audit Logs", "System Monitoring"],
        "experience": 10.0,
        "status": "Active",
        "designation": "Principal System Administrator",
        "department": "IT Operations",
        "password": "$2b$12$70CnBHcak7G/uvHdtwgI8O68wfPR3L9VVJyP.O1mbVgKl7Sk8W4wS"  # "admin123"
    }
]


# ══════════════════════════════════════════════════════════════════════════════
# 2. DEFAULT PROJECTS (10 Diverse Multi-Industry Enterprise Projects)
# ══════════════════════════════════════════════════════════════════════════════

DEFAULT_PROJECTS = [
    {
        "project_id": "PRJ-FIN-001",
        "project_name": "Autonomous AI Financial Fraud Detection & Compliance Engine",
        "project_type": "Client Project",
        "business_unit": "BFSI Transformation",
        "domain": "FinTech / GenAI & Compliance",
        "project_overview": {
            "objective": "Build high-throughput autonomous fraud detection and anti-money laundering (AML) graph models processing 50,000+ real-time transaction events per second.",
            "problem_statement": "Legacy rule-based detection systems yield high false-positive rates (38%), slowing legitimate high-value cross-border financial settlements.",
            "expected_outcomes": [
                "Sub-50ms transaction anomaly detection pipeline",
                "92% reduction in false-positive AML compliance alerts",
                "Automated FinCEN compliance regulatory filing summaries using GenAI"
            ]
        },
        "project_duration": {
            "start_date": "2026-03-01",
            "expected_end_date": "2026-11-30",
            "engagement_type": "Full-Time Dedicated"
        },
        "required_roles": [
            {
                "role_name": "Senior AI/ML Engineer",
                "role_level": "Senior",
                "headcount": 2,
                "deployment_priority": "High"
            },
            {
                "role_name": "Backend Python API Developer",
                "role_level": "Mid",
                "headcount": 2,
                "deployment_priority": "High"
            }
        ],
        "required_skills": [
            {"skill_name": "Python", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "FastAPI", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "GenAI", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "PyTorch", "required_level": "Intermediate", "mandatory": True},
            {"skill_name": "SQL", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Kafka", "required_level": "Intermediate", "mandatory": False}
        ],
        "responsibilities": [
            "Architect asynchronous FastAPI microservices for low-latency scoring",
            "Train and deploy transformer-based anomaly detection models with PyTorch",
            "Design multi-tenant PostgreSQL partitions and transaction event consumers"
        ],
        "delivery_model": {
            "methodology": "Scrum",
            "sprint_length_weeks": 2,
            "communication_mode": "Daily Standups & Sprint Demos"
        },
        "deployment_readiness_criteria": {
            "minimum_skill_match_percentage": 75,
            "simulation_score_threshold": 70
        },
        "status": {
            "current_status": "Open",
            "deployment_stage": "Team Formation",
            "last_updated": "2026-02-15"
        }
    },
    {
        "project_id": "PRJ-RETAIL-002",
        "project_name": "Next-Gen Omni-Channel E-Commerce & Microservices Architecture",
        "project_type": "Client Project",
        "business_unit": "Digital Commerce",
        "domain": "Retail & E-Commerce / Cloud",
        "project_overview": {
            "objective": "Transform a legacy retail storefront into a headless microservices commerce engine handling 100M+ monthly active shoppers with zero-downtime flash sales.",
            "problem_statement": "Monolithic store bottlenecks prevent localized product catalog updates and cause checkout outages during peak promotional spikes.",
            "expected_outcomes": [
                "10x peak checkout concurrency with sub-second page loads",
                "Decoupled headless storefront powered by React and modern Node.js APIs",
                "Automated blue/green zero-downtime deployment workflows on AWS"
            ]
        },
        "project_duration": {
            "start_date": "2026-03-15",
            "expected_end_date": "2026-10-31",
            "engagement_type": "Full-Time Dedicated"
        },
        "required_roles": [
            {
                "role_name": "Senior Full Stack Engineer",
                "role_level": "Senior",
                "headcount": 3,
                "deployment_priority": "High"
            },
            {
                "role_name": "Cloud DevOps Engineer",
                "role_level": "Mid",
                "headcount": 1,
                "deployment_priority": "Medium"
            }
        ],
        "required_skills": [
            {"skill_name": "React", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Node.js", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "TypeScript", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Docker", "required_level": "Intermediate", "mandatory": True},
            {"skill_name": "AWS", "required_level": "Intermediate", "mandatory": True},
            {"skill_name": "REST API", "required_level": "Advanced", "mandatory": True}
        ],
        "responsibilities": [
            "Build responsive client applications using React and modular state management",
            "Develop resilient Node.js microservices with distributed caching in Redis",
            "Containerize microservices with Docker and deploy on AWS ECS/EKS clusters"
        ],
        "delivery_model": {
            "methodology": "Agile",
            "sprint_length_weeks": 2,
            "communication_mode": "Daily Standups & Weekly Retros"
        },
        "deployment_readiness_criteria": {
            "minimum_skill_match_percentage": 70,
            "simulation_score_threshold": 65
        },
        "status": {
            "current_status": "Open",
            "deployment_stage": "Architecture Validation",
            "last_updated": "2026-02-18"
        }
    },
    {
        "project_id": "PRJ-HEALTH-003",
        "project_name": "Healthcare Patient Analytics & Telemedicine Diagnostic Hub",
        "project_type": "Client Project",
        "business_unit": "Healthcare & Life Sciences",
        "domain": "HealthTech / Clinical Informatics",
        "project_overview": {
            "objective": "Engineer a HIPAA-compliant telemedicine analytics portal that surfaces predictive patient risk biomarkers to clinicians in real time.",
            "problem_statement": "Fragmented Electronic Health Record (EHR) data delays critical intensive care intervention for chronic cardiac patients.",
            "expected_outcomes": [
                "Unified FHIR and HL7 clinical event stream aggregation",
                "Automated patient deterioration score computation in <3 seconds",
                "Full SOC-2 and HIPAA audited cryptographic access controls"
            ]
        },
        "project_duration": {
            "start_date": "2026-04-01",
            "expected_end_date": "2026-12-31",
            "engagement_type": "Full-Time Dedicated"
        },
        "required_roles": [
            {
                "role_name": "Healthcare Data Engineer",
                "role_level": "Senior",
                "headcount": 1,
                "deployment_priority": "High"
            },
            {
                "role_name": "Python Backend Specialist",
                "role_level": "Mid",
                "headcount": 2,
                "deployment_priority": "High"
            }
        ],
        "required_skills": [
            {"skill_name": "Python", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "FastAPI", "required_level": "Intermediate", "mandatory": True},
            {"skill_name": "SQL", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Docker", "required_level": "Intermediate", "mandatory": True},
            {"skill_name": "ML", "required_level": "Intermediate", "mandatory": False},
            {"skill_name": "REST API", "required_level": "Advanced", "mandatory": True}
        ],
        "responsibilities": [
            "Construct robust asynchronous data ingestion services using FastAPI",
            "Author secure SQL schemas and optimized clinical time-series queries",
            "Implement automated anomaly flags for critical patient vital signs"
        ],
        "delivery_model": {
            "methodology": "Scrum",
            "sprint_length_weeks": 2,
            "communication_mode": "Bi-weekly Sprints with Clinical Advisors"
        },
        "deployment_readiness_criteria": {
            "minimum_skill_match_percentage": 75,
            "simulation_score_threshold": 70
        },
        "status": {
            "current_status": "Open",
            "deployment_stage": "Team Formation",
            "last_updated": "2026-02-20"
        }
    },
    {
        "project_id": "PRJ-DEVOPS-004",
        "project_name": "Enterprise Cloud Infrastructure Migration & GitOps CI/CD Automation",
        "project_type": "Internal Innovation",
        "business_unit": "Enterprise Infrastructure",
        "domain": "Cloud Infrastructure & SRE",
        "project_overview": {
            "objective": "Modernize enterprise infrastructure by migrating 200+ legacy on-premises virtual machines to multi-region AWS Kubernetes clusters with GitOps workflows.",
            "problem_statement": "Manual hardware provisioning creates 3-week deployment lags and high operational maintenance overhead.",
            "expected_outcomes": [
                "Zero-downtime infrastructure migration with automated rollback",
                "99.99% service availability backed by automated self-healing Kubernetes pods",
                "Single-pane-of-glass observability with Prometheus and Grafana dashboards"
            ]
        },
        "project_duration": {
            "start_date": "2026-03-01",
            "expected_end_date": "2026-09-30",
            "engagement_type": "Full-Time Dedicated"
        },
        "required_roles": [
            {
                "role_name": "Senior Cloud DevOps Architect",
                "role_level": "Senior",
                "headcount": 2,
                "deployment_priority": "High"
            },
            {
                "role_name": "Site Reliability Engineer (SRE)",
                "role_level": "Mid",
                "headcount": 2,
                "deployment_priority": "High"
            }
        ],
        "required_skills": [
            {"skill_name": "AWS", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Docker", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Kubernetes", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Python", "required_level": "Intermediate", "mandatory": True},
            {"skill_name": "Git", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Terraform", "required_level": "Intermediate", "mandatory": False}
        ],
        "responsibilities": [
            "Write modular Terraform scripts for Infrastructure as Code (IaC) on AWS",
            "Configure Kubernetes ingress controllers, security policies, and helm charts",
            "Automate robust GitHub Actions CI/CD deployment pipelines"
        ],
        "delivery_model": {
            "methodology": "Kanban",
            "sprint_length_weeks": 1,
            "communication_mode": "Daily Standups & Async Slack Sync"
        },
        "deployment_readiness_criteria": {
            "minimum_skill_match_percentage": 70,
            "simulation_score_threshold": 75
        },
        "status": {
            "current_status": "Open",
            "deployment_stage": "Migration Wave 1",
            "last_updated": "2026-02-12"
        }
    },
    {
        "project_id": "PRJ-CYBER-005",
        "project_name": "Zero-Trust Enterprise Cyber Threat Intelligence & SOC Platform",
        "project_type": "Client Project",
        "business_unit": "Enterprise Security",
        "domain": "Cybersecurity & InfoSec",
        "project_overview": {
            "objective": "Deploy a centralized security orchestration and automated response (SOAR) platform to proactively isolate infected endpoints in under 60 seconds.",
            "problem_statement": "Proliferation of sophisticated phishing and zero-day perimeter attacks overwhelming human Security Operations Center (SOC) teams.",
            "expected_outcomes": [
                "Automated threat ingestion and IOC correlation across 500k daily events",
                "Instant automated firewall rule quarantine for verified malicious IPs",
                "Comprehensive forensic audit trail complying with ISO 27001 standards"
            ]
        },
        "project_duration": {
            "start_date": "2026-04-15",
            "expected_end_date": "2026-11-15",
            "engagement_type": "Contract"
        },
        "required_roles": [
            {
                "role_name": "Security Automation Engineer",
                "role_level": "Senior",
                "headcount": 1,
                "deployment_priority": "High"
            },
            {
                "role_name": "Python Security Developer",
                "role_level": "Mid",
                "headcount": 2,
                "deployment_priority": "Medium"
            }
        ],
        "required_skills": [
            {"skill_name": "Python", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Linux", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Docker", "required_level": "Intermediate", "mandatory": True},
            {"skill_name": "REST API", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "SQL", "required_level": "Intermediate", "mandatory": False},
            {"skill_name": "Elasticsearch", "required_level": "Intermediate", "mandatory": False}
        ],
        "responsibilities": [
            "Build Python security automation daemons and API webhooks",
            "Index security logs into high-performance Elasticsearch clusters",
            "Harden Docker container images and Linux server environments"
        ],
        "delivery_model": {
            "methodology": "Scrum",
            "sprint_length_weeks": 2,
            "communication_mode": "SecOps Standups & Red-Team Reviews"
        },
        "deployment_readiness_criteria": {
            "minimum_skill_match_percentage": 65,
            "simulation_score_threshold": 70
        },
        "status": {
            "current_status": "Open",
            "deployment_stage": "Initial Planning",
            "last_updated": "2026-02-14"
        }
    },
    {
        "project_id": "PRJ-SUPPLY-006",
        "project_name": "Global Supply Chain Logistics & Predictive IoT Routing Hub",
        "project_type": "Client Project",
        "business_unit": "Manufacturing & Logistics",
        "domain": "Logistics & Supply Chain / IoT",
        "project_overview": {
            "objective": "Build a real-time tracking and predictive logistics dispatch engine streaming telemetry from 10,000+ container freighters worldwide.",
            "problem_statement": "Unexpected port congestions and route detours cause multimillion-dollar inventory spoilage and delayed shipping commitments.",
            "expected_outcomes": [
                "Real-time GPS and temperature telematics ingestion via Apache Kafka",
                "Predictive rerouting algorithms saving an estimated 14% fuel costs",
                "High-performance Java microservices handling 250k state changes/min"
            ]
        },
        "project_duration": {
            "start_date": "2026-03-01",
            "expected_end_date": "2026-10-15",
            "engagement_type": "Full-Time Dedicated"
        },
        "required_roles": [
            {
                "role_name": "Lead Java Backend Architect",
                "role_level": "Senior",
                "headcount": 2,
                "deployment_priority": "High"
            },
            {
                "role_name": "IoT Stream Data Engineer",
                "role_level": "Mid",
                "headcount": 1,
                "deployment_priority": "Medium"
            }
        ],
        "required_skills": [
            {"skill_name": "Java", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Spring Boot", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "SQL", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Kafka", "required_level": "Intermediate", "mandatory": True},
            {"skill_name": "AWS", "required_level": "Intermediate", "mandatory": False},
            {"skill_name": "Docker", "required_level": "Intermediate", "mandatory": False}
        ],
        "responsibilities": [
            "Develop resilient Spring Boot microservices with reactive data streams",
            "Configure Kafka event topics with exactly-once delivery guarantees",
            "Manage relational geodatabases and complex spatial queries in PostgreSQL"
        ],
        "delivery_model": {
            "methodology": "Scrum",
            "sprint_length_weeks": 2,
            "communication_mode": "Daily Standups"
        },
        "deployment_readiness_criteria": {
            "minimum_skill_match_percentage": 75,
            "simulation_score_threshold": 70
        },
        "status": {
            "current_status": "Open",
            "deployment_stage": "Sprint 3 In-Progress",
            "last_updated": "2026-02-19"
        }
    },
    {
        "project_id": "PRJ-EDTECH-007",
        "project_name": "Adaptive Multi-Modal AI Learning & Student Tutoring System",
        "project_type": "Internal Innovation",
        "business_unit": "Digital Learning Solutions",
        "domain": "EdTech / GenAI & Adaptive Learning",
        "project_overview": {
            "objective": "Create an intelligent AI tutor that generates dynamic code tutorials, quizzes, and customized learning milestones based on individual student gaps.",
            "problem_statement": "Generic online courses suffer from a 91% student dropout rate due to lack of personalized feedback and targeted task demos.",
            "expected_outcomes": [
                "Real-time RAG-driven student question answering with under 1.5s latency",
                "Dynamic code evaluation sandbox providing instant debugging feedback",
                "Over 70% projected increase in student completion milestones"
            ]
        },
        "project_duration": {
            "start_date": "2026-02-01",
            "expected_end_date": "2026-08-31",
            "engagement_type": "Full-Time Dedicated"
        },
        "required_roles": [
            {
                "role_name": "Senior GenAI Application Developer",
                "role_level": "Senior",
                "headcount": 1,
                "deployment_priority": "High"
            },
            {
                "role_name": "Frontend Interactive UI Developer",
                "role_level": "Mid",
                "headcount": 2,
                "deployment_priority": "High"
            }
        ],
        "required_skills": [
            {"skill_name": "React", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Python", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "FastAPI", "required_level": "Intermediate", "mandatory": True},
            {"skill_name": "GenAI", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "LangChain", "required_level": "Intermediate", "mandatory": True},
            {"skill_name": "SQL", "required_level": "Intermediate", "mandatory": False}
        ],
        "responsibilities": [
            "Construct responsive interactive tutoring UIs with React and live syntax highlights",
            "Build Retrieval-Augmented Generation (RAG) and semantic caching pipelines in Python",
            "Implement automated evaluation scorecards to measure generated tutor accuracy"
        ],
        "delivery_model": {
            "methodology": "Agile",
            "sprint_length_weeks": 2,
            "communication_mode": "Daily Collaboration & Pair Programming"
        },
        "deployment_readiness_criteria": {
            "minimum_skill_match_percentage": 70,
            "simulation_score_threshold": 65
        },
        "status": {
            "current_status": "Open",
            "deployment_stage": "Alpha Prototype",
            "last_updated": "2026-02-16"
        }
    },
    {
        "project_id": "PRJ-INS-008",
        "project_name": "Automated Insurance Claims Processing & Document Vision AI",
        "project_type": "Client Project",
        "business_unit": "Financial Services",
        "domain": "InsurTech / Computer Vision & ML",
        "project_overview": {
            "objective": "Automate vehicle collision assessment and medical bill claims by analyzing multi-page claim documents and damage photos via multimodal computer vision.",
            "problem_statement": "Manual human review of damaged vehicle photos and handwritten repair invoices takes an average of 14 days per claim.",
            "expected_outcomes": [
                "Reduction in claim adjudication time from 14 days to under 4 hours",
                "94% accuracy in automated vehicle damage severity classification",
                "Automated detection of fraudulent duplicate invoice submissions"
            ]
        },
        "project_duration": {
            "start_date": "2026-03-20",
            "expected_end_date": "2026-11-20",
            "engagement_type": "Full-Time Dedicated"
        },
        "required_roles": [
            {
                "role_name": "Computer Vision AI Scientist",
                "role_level": "Senior",
                "headcount": 1,
                "deployment_priority": "High"
            },
            {
                "role_name": "Python ML Pipeline Engineer",
                "role_level": "Mid",
                "headcount": 2,
                "deployment_priority": "High"
            }
        ],
        "required_skills": [
            {"skill_name": "Python", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "PyTorch", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "FastAPI", "required_level": "Intermediate", "mandatory": True},
            {"skill_name": "ML", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Docker", "required_level": "Intermediate", "mandatory": True},
            {"skill_name": "SQL", "required_level": "Intermediate", "mandatory": False}
        ],
        "responsibilities": [
            "Train and fine-tune convolutional and vision transformer models with PyTorch",
            "Package model inference servers into scalable Docker containers",
            "Build secure FastAPI endpoints for client claim document submission"
        ],
        "delivery_model": {
            "methodology": "Scrum",
            "sprint_length_weeks": 2,
            "communication_mode": "Daily Standups & Weekly Model Metric Reviews"
        },
        "deployment_readiness_criteria": {
            "minimum_skill_match_percentage": 75,
            "simulation_score_threshold": 70
        },
        "status": {
            "current_status": "Open",
            "deployment_stage": "Model Exploration",
            "last_updated": "2026-02-17"
        }
    },
    {
        "project_id": "PRJ-ENERGY-009",
        "project_name": "Smart Grid Renewable Energy Optimization & Smart Meter Analytics",
        "project_type": "Client Project",
        "business_unit": "Sustainable Infrastructure",
        "domain": "CleanTech / Smart Energy",
        "project_overview": {
            "objective": "Deliver predictive solar and wind power load-balancing algorithms across 1.2M municipal smart meters to prevent regional blackouts.",
            "problem_statement": "Fluctuating renewable generation creates unpredictable voltage surges and energy waste across local power substations.",
            "expected_outcomes": [
                "24-hour ahead renewable generation forecasting with 91% accuracy",
                "Real-time grid load balancing dashboard for utility dispatchers",
                "18% reduction in fossil-fuel auxiliary generator standby costs"
            ]
        },
        "project_duration": {
            "start_date": "2026-04-01",
            "expected_end_date": "2026-10-31",
            "engagement_type": "Full-Time Dedicated"
        },
        "required_roles": [
            {
                "role_name": "Energy Data Scientist",
                "role_level": "Senior",
                "headcount": 1,
                "deployment_priority": "High"
            },
            {
                "role_name": "Full Stack Dashboard Developer",
                "role_level": "Mid",
                "headcount": 2,
                "deployment_priority": "Medium"
            }
        ],
        "required_skills": [
            {"skill_name": "Python", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "SQL", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "React", "required_level": "Intermediate", "mandatory": True},
            {"skill_name": "Node.js", "required_level": "Intermediate", "mandatory": False},
            {"skill_name": "AWS", "required_level": "Intermediate", "mandatory": False}
        ],
        "responsibilities": [
            "Develop time-series predictive models forecasting kilowatt-hour demand",
            "Design responsive utility operations dashboards with React and interactive charts",
            "Manage distributed PostgreSQL time-series databases for rapid querying"
        ],
        "delivery_model": {
            "methodology": "Agile",
            "sprint_length_weeks": 2,
            "communication_mode": "Weekly Sprint Planning & Review"
        },
        "deployment_readiness_criteria": {
            "minimum_skill_match_percentage": 65,
            "simulation_score_threshold": 65
        },
        "status": {
            "current_status": "Open",
            "deployment_stage": "Planning",
            "last_updated": "2026-02-11"
        }
    },
    {
        "project_id": "PRJ-MEDIA-010",
        "project_name": "Real-Time Video Streaming & Global CDN Edge Computing",
        "project_type": "Client Project",
        "business_unit": "Interactive Media",
        "domain": "Media & Entertainment / Edge Computing",
        "project_overview": {
            "objective": "Build ultra-low latency WebRTC video broadcast infrastructure serving 5M+ concurrent global viewers for premier esports tournaments.",
            "problem_statement": "Standard HLS streaming incurs 15-20 second latency, degrading user engagement during interactive live auctions and tournaments.",
            "expected_outcomes": [
                "Sub-500ms global glass-to-glass video latency across 6 continents",
                "Dynamic edge bitrate transcoding adapting to fluctuating mobile bandwidth",
                "Interactive chat and engagement reactions scaling to 1M messages/second"
            ]
        },
        "project_duration": {
            "start_date": "2026-03-01",
            "expected_end_date": "2026-12-15",
            "engagement_type": "Full-Time Dedicated"
        },
        "required_roles": [
            {
                "role_name": "Streaming Media Engineer",
                "role_level": "Senior",
                "headcount": 2,
                "deployment_priority": "High"
            },
            {
                "role_name": "Frontend WebRTC Developer",
                "role_level": "Mid",
                "headcount": 2,
                "deployment_priority": "High"
            }
        ],
        "required_skills": [
            {"skill_name": "Node.js", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "React", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "TypeScript", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "Docker", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "AWS", "required_level": "Advanced", "mandatory": True},
            {"skill_name": "REST API", "required_level": "Advanced", "mandatory": True}
        ],
        "responsibilities": [
            "Build low-latency streaming endpoints with Node.js and WebSocket clusters",
            "Implement high-performance custom video player controls with React",
            "Orchestrate containerized edge routing nodes across global AWS regions"
        ],
        "delivery_model": {
            "methodology": "Scrum",
            "sprint_length_weeks": 2,
            "communication_mode": "Daily Standups & Live Broadcast Tests"
        },
        "deployment_readiness_criteria": {
            "minimum_skill_match_percentage": 75,
            "simulation_score_threshold": 70
        },
        "status": {
            "current_status": "Open",
            "deployment_stage": "Core Architecture",
            "last_updated": "2026-02-19"
        }
    }
]


# ══════════════════════════════════════════════════════════════════════════════
# 3. DEFAULT EMPLOYEE PROFILES (8 Complete Evaluated Profiles)
# ══════════════════════════════════════════════════════════════════════════════

DEFAULT_PROFILES = [
    {
        "employee_id": "E001",
        "email": "rahul@aionboarding.com",
        "name": "Rahul Shah",
        "current_role_summary": "Full Stack developer specializing in modern web applications, FastAPI backends, and Generative AI/LLM integrations with real-time vector search.",
        "desired_role_summary": "Senior AI Application Engineer designing high-throughput API microservices, autonomous RAG pipelines, and responsive analytics portals.",
        "experience_summary": "2.5 years of industry experience across end-to-end SDLC, delivering responsive React frontends, Python REST APIs, and fine-tuning PyTorch models.",
        "years_of_experience": 2.5,
        "extracted_skills": ["Python", "FastAPI", "React", "GenAI", "REST API", "SQL", "PyTorch", "Git", "Node.js", "ML"],
        "merged_skills": ["React", "Node.js", "GenAI", "REST API", "Git", "Python", "Java", "FastAPI", "SQL", "ML", "AI", "PyTorch"],
        "soft_skills": {
            "communication": 4.25,
            "collaboration": 4.50,
            "problem_solving": 4.85,
            "ownership": 4.40
        },
        "learning_interests": [
            "Advanced Multi-Agent Orchestration (LangChain / LangGraph), Distributed Vector Search, and High-Performance Cloud Architectures."
        ],
        "overall_score": 4.45,
        "readiness": "High",
        "tech_readiness": 4.6,
        "domain_knowledge": 4.3,
        "experience": 2.5
    },
    {
        "employee_id": "E002",
        "email": "anita@aionboarding.com",
        "name": "Anita Verma",
        "current_role_summary": "Lead Backend Architect with deep expertise in enterprise Java, Spring Boot microservices, Kafka event streaming, and AWS cloud migrations.",
        "desired_role_summary": "Principal Enterprise Architect leading mission-critical banking and supply chain infrastructure transformations.",
        "experience_summary": "5.5 years designing distributed, fault-tolerant transactional backends with 99.99% availability.",
        "years_of_experience": 5.5,
        "extracted_skills": ["Java", "Spring Boot", "AWS", "Kafka", "Microservices", "SQL", "Docker"],
        "merged_skills": ["Java", "Spring Boot", "AWS", "Kafka", "Microservices", "SQL", "Docker"],
        "soft_skills": {
            "communication": 4.60,
            "collaboration": 4.80,
            "problem_solving": 4.70,
            "ownership": 4.90
        },
        "learning_interests": [
            "Cloud-native event-driven architectures, Kubernetes service mesh, and zero-trust security."
        ],
        "overall_score": 4.75,
        "readiness": "High",
        "tech_readiness": 4.8,
        "domain_knowledge": 4.7,
        "experience": 5.5
    },
    {
        "employee_id": "E003",
        "email": "priya@aionboarding.com",
        "name": "Priya Nair",
        "current_role_summary": "AI/ML Engineer focused on natural language processing, LLM fine-tuning, LangChain applications, and vector database embeddings.",
        "desired_role_summary": "Staff AI Scientist driving foundational GenAI adoption and multimodal AI models across healthcare and education.",
        "experience_summary": "3.5 years of machine learning pipeline development, data curation, model benchmarking, and Dockerized inference deployments.",
        "years_of_experience": 3.5,
        "extracted_skills": ["Python", "FastAPI", "GenAI", "LangChain", "SQL", "ML", "PyTorch", "Docker"],
        "merged_skills": ["Python", "FastAPI", "GenAI", "LangChain", "SQL", "ML", "PyTorch", "Docker"],
        "soft_skills": {
            "communication": 4.10,
            "collaboration": 4.30,
            "problem_solving": 4.75,
            "ownership": 4.20
        },
        "learning_interests": [
            "Retrieval-Augmented Generation (RAG) evaluation frameworks, LLM quantization, and fine-tuning with LoRA."
        ],
        "overall_score": 4.35,
        "readiness": "High",
        "tech_readiness": 4.5,
        "domain_knowledge": 4.2,
        "experience": 3.5
    },
    {
        "employee_id": "E004",
        "email": "vikram@aionboarding.com",
        "name": "Vikram Joshi",
        "current_role_summary": "Cloud and DevOps Architect specializing in Infrastructure as Code (Terraform), Kubernetes cluster orchestration, and automated CI/CD pipelines.",
        "desired_role_summary": "Principal Site Reliability Engineer (SRE) managing multi-cloud enterprise infrastructure and automated incident remediation.",
        "experience_summary": "6.0 years automating cloud environments, containerizing applications, and architecting zero-downtime migration strategies.",
        "years_of_experience": 6.0,
        "extracted_skills": ["AWS", "Docker", "Kubernetes", "Terraform", "Linux", "Git", "Python", "CI/CD"],
        "merged_skills": ["AWS", "Docker", "Kubernetes", "Terraform", "Linux", "Git", "Python", "CI/CD"],
        "soft_skills": {
            "communication": 4.30,
            "collaboration": 4.40,
            "problem_solving": 4.90,
            "ownership": 4.80
        },
        "learning_interests": [
            "GitOps workflows with ArgoCD, eBPF network observability, and multi-region Kubernetes failover."
        ],
        "overall_score": 4.65,
        "readiness": "High",
        "tech_readiness": 4.8,
        "domain_knowledge": 4.5,
        "experience": 6.0
    },
    {
        "employee_id": "E005",
        "email": "sneha@aionboarding.com",
        "name": "Sneha Patil",
        "current_role_summary": "Data Analytics & BI Engineer specializing in automated ETL pipelines, PostgreSQL data marts, and executive Power BI dashboards.",
        "desired_role_summary": "Lead Business Intelligence Engineer translating complex enterprise transactional data into actionable strategic KPIs.",
        "experience_summary": "3.0 years developing SQL analytics schemas, optimizing query performance, and delivering interactive visualizations.",
        "years_of_experience": 3.0,
        "extracted_skills": ["Python", "SQL", "Power BI", "PostgreSQL", "Tableau", "Data Modeling", "ETL"],
        "merged_skills": ["Python", "SQL", "Power BI", "PostgreSQL", "Tableau", "Data Modeling", "ETL"],
        "soft_skills": {
            "communication": 4.40,
            "collaboration": 4.60,
            "problem_solving": 4.30,
            "ownership": 4.10
        },
        "learning_interests": [
            "Data mesh architectures, real-time streaming analytics with dbt and Snowflake, and predictive forecasting."
        ],
        "overall_score": 4.15,
        "readiness": "Moderate",
        "tech_readiness": 4.2,
        "domain_knowledge": 4.1,
        "experience": 3.0
    },
    {
        "employee_id": "E006",
        "email": "arjun@aionboarding.com",
        "name": "Arjun Mehta",
        "current_role_summary": "Senior Full Stack Engineer building responsive web applications using React, TypeScript, Node.js, and MongoDB.",
        "desired_role_summary": "Staff Full Stack Engineer leading digital retail and e-commerce consumer-facing platform initiatives.",
        "experience_summary": "4.5 years delivering high-performance Single Page Applications (SPAs), GraphQL APIs, and Dockerized microservices.",
        "years_of_experience": 4.5,
        "extracted_skills": ["React", "TypeScript", "Node.js", "REST API", "Docker", "GraphQL", "MongoDB"],
        "merged_skills": ["React", "TypeScript", "Node.js", "REST API", "Docker", "GraphQL", "MongoDB"],
        "soft_skills": {
            "communication": 4.20,
            "collaboration": 4.50,
            "problem_solving": 4.60,
            "ownership": 4.50
        },
        "learning_interests": [
            "Next.js Server Components, WebAssembly in browsers, and micro-frontend federation."
        ],
        "overall_score": 4.40,
        "readiness": "High",
        "tech_readiness": 4.5,
        "domain_knowledge": 4.3,
        "experience": 4.5
    },
    {
        "employee_id": "E007",
        "email": "ritu@aionboarding.com",
        "name": "Ritu Sharma",
        "current_role_summary": "Cyber Threat Analyst focused on incident response, security automation scripts in Python, Linux log forensics, and SIEM monitoring.",
        "desired_role_summary": "Lead Information Security Engineer architecting zero-trust perimeter defenses and automated threat hunting.",
        "experience_summary": "4.0 years conducting SOC operations, investigating security vulnerabilities, and automating alert triage.",
        "years_of_experience": 4.0,
        "extracted_skills": ["Python", "Linux", "SIEM", "Cybersecurity", "Docker", "REST API", "Elasticsearch"],
        "merged_skills": ["Python", "Linux", "SIEM", "Cybersecurity", "Docker", "REST API", "Elasticsearch"],
        "soft_skills": {
            "communication": 4.15,
            "collaboration": 4.20,
            "problem_solving": 4.70,
            "ownership": 4.60
        },
        "learning_interests": [
            "Cloud security posture management (CSPM), automated red-team simulations, and AI threat modeling."
        ],
        "overall_score": 4.30,
        "readiness": "High",
        "tech_readiness": 4.4,
        "domain_knowledge": 4.2,
        "experience": 4.0
    },
    {
        "employee_id": "E008",
        "email": "david@aionboarding.com",
        "name": "David Chen",
        "current_role_summary": "IoT and Distributed Systems Engineer building real-time telemetry streaming platforms with Java, Kafka, and Redis caching.",
        "desired_role_summary": "Senior IoT Solutions Architect scaling industrial automation and connected vehicle platforms.",
        "experience_summary": "5.0 years designing high-throughput event ingestion systems for industrial sensors and edge devices.",
        "years_of_experience": 5.0,
        "extracted_skills": ["Java", "Spring Boot", "Kafka", "AWS", "Docker", "Redis", "IoT"],
        "merged_skills": ["Java", "Spring Boot", "Kafka", "AWS", "Docker", "Redis", "IoT"],
        "soft_skills": {
            "communication": 4.10,
            "collaboration": 4.40,
            "problem_solving": 4.65,
            "ownership": 4.50
        },
        "learning_interests": [
            "MQTT broker clustering, edge AI inference with tinyML, and event-driven microservices."
        ],
        "overall_score": 4.40,
        "readiness": "High",
        "tech_readiness": 4.5,
        "domain_knowledge": 4.3,
        "experience": 5.0
    }
]
