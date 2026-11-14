export interface ChatbotQuestionItem {
  question: string;
  example: string;
}

export type TopicName =
  | "Role"
  | "Skills"
  | "Experience"
  | "Communication"
  | "Ownership"
  | "Collaboration"
  | "Problem-Solving"
  | "Learning"
  | "Workstyle"
  | "Validation";

export type ChatbotQuestionsMap = Record<string, ChatbotQuestionItem[]>;

export const chatbotQuestions: ChatbotQuestionsMap = {
  Role: [
    {
      question: "Can you briefly describe your current role and the type of work you handle on a regular basis?",
      example:
        "I work as a software developer. My day-to-day responsibilities include developing new features, fixing bugs, reviewing code, and working with my team to deliver updates on time.",
    },
    {
      question: "What kind of role or responsibilities would you like to work on in the future?",
      example:
        "I would like to work in a backend-focused role where I can design APIs, work with databases, and contribute to scalable system architecture.",
    },
  ],

  Skills: [
    {
      question: "How would you describe your current technical and functional skills in your own words?",
      example:
        "I have good experience in backend development using Python and Java. I am comfortable building REST APIs, working with relational databases, and have basic knowledge of frontend technologies like HTML and CSS.",
    },
    {
      question: "Which skills or technologies do you use most frequently in your daily work?",
      example: "In my daily work, I mostly use Python, FastAPI, SQL, Git for version control, and debugging tools to identify and fix issues.",
    },
    {
      question: "Are there any tools, technologies, or working methodologies that you feel confident using?",
      example:
        "I am comfortable working with Agile processes, Git-based workflows, REST API development, and have basic exposure to cloud platforms.",
    },
  ],

  Experience: [
    {
      question: "How would you summarize your overall professional experience so far?",
      example:
        "So far, I have worked on both internal tools and client-facing applications, which helped me understand the full development lifecycle from requirement gathering to deployment.",
    },
    {
      question: "What types of projects or tasks have you worked on in the past?",
      example: "I have worked on CRUD-based applications, authentication and authorization modules, admin dashboards, and small automation scripts.",
    },
    {
      question: "Which areas of work have you spent the most time working on hands-on?",
      example: "Most of my hands-on experience has been in backend development, API integrations, and database-related tasks.",
    },
  ],

  Communication: [
    {
      question: "How would you describe the way you communicate with others in a professional setting?",
      example:
        "I communicate in a clear and respectful manner. I make sure to ask questions when requirements are unclear and provide timely updates on my progress.",
    },
    {
      question: "What has been your experience working as part of a team?",
      example:
        "I have worked in small to medium-sized teams where collaboration, regular discussions, and peer support were important to complete work successfully.",
    },
    {
      question: "How do you usually collaborate with teammates or cross-functional teams?",
      example: "I collaborate through regular meetings, shared documentation, and tools like Jira and Slack to stay aligned with everyone.",
    },
  ],

  Ownership: [
    {
      question: "How do you usually plan and complete the tasks assigned to you?",
      example:
        "I start by understanding the requirement clearly, break the task into smaller steps, set timelines, and track progress until the task is completed.",
    },
    {
      question: "What type of work or responsibilities do you normally take ownership of?",
      example: "I usually take ownership of implementing features end-to-end, including development, basic testing, and proper handover to the team.",
    },
    {
      question: "How do you make sure your work is delivered on time and with good quality?",
      example: "I follow coding best practices, test my work thoroughly, and communicate early if I see any risks to timelines.",
    },
  ],

  Collaboration: [
    {
      question: "What experience do you have working with stakeholders, clients, or other internal teams?",
      example: "I have mostly worked with internal stakeholders to understand requirements, clarify expectations, and share progress updates.",
    },
    {
      question: "How do you manage work when multiple people or teams are involved?",
      example: "I rely on clear communication, defined responsibilities, shared documents, and regular follow-ups to ensure everyone stays aligned.",
    },
    {
      question: "What helps you stay aligned and avoid misunderstandings while working with others?",
      example: "Having clear requirements, written documentation, meeting notes, and confirmation of next steps helps me stay aligned.",
    },
  ],

  "Problem-Solving": [
    {
      question: "How do you usually approach solving problems in your work?",
      example:
        "I first understand the problem clearly, analyze possible solutions, discuss if needed, and then implement and test the best solution.",
    },
    {
      question: "What do you do when you face a new or unfamiliar challenge?",
      example:
        "I research the topic, refer to documentation, ask for guidance when needed, and try small experiments to learn and solve the problem.",
    },
  ],

  Learning: [
    {
      question: "How do you usually learn or adapt when you need to work with new tools or technologies?",
      example: "I learn by reading documentation, watching tutorials, practicing with small tasks, and taking help from teammates when required.",
    },
    {
      question: "Which skills or areas are you currently interested in improving or learning next?",
      example: "I want to improve my system design skills and learn more about cloud-native and AI-driven applications.",
    },
  ],

  Workstyle: [
    {
      question: "How would you describe your preferred way of working?",
      example: "I prefer working in a structured environment with clear goals, but I also like having flexibility to explore better solutions.",
    },
    {
      question: "What kind of work or responsibilities motivate you the most?",
      example: "I feel most motivated when I work on meaningful tasks that solve real problems and allow me to see the impact of my work.",
    },
  ],

  Validation: [
    {
      question: "Does the profile summary generated by the AI accurately represent your skills and experience?",
      example: "Yes, the summary reflects my experience accurately. Most of my skills and past work have been captured well.",
    },
    {
      question: "Would you like to update, add, or clarify anything in the generated profile?",
      example: "I would like to add more details about the backend projects I have worked on and the technologies used.",
    },
  ],
};

// Backwards-compatible alias for existing imports
export const Chat_bot_questions = chatbotQuestions;
