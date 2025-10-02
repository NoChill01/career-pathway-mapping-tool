const SampleRowData = [
  {
    jobR: "Agile Project Manager",
    sector: "Digitalization and Smart Technologies",
    jobD: "Manages projects using agile methodologies, facilitating collaboration, adapting to changes, and delivering iterative improvements.",
    skill: "Knowledge of agile frameworks (e.g., Scrum, Kanban), Facilitation and coaching skills, Adaptability, Communication and teamwork",
    potentialTransitionRoles: "Product Owner, Project Manager, Digital Transformation Manager"
  },
  {
    jobR: "AI Engineer in Energy Systems",
    sector: "Digitalization and Smart Technologies",
    jobD: "Develops AI and machine learning models to optimize energy systems, enhance efficiency, predict maintenance needs, and support decision-making.",
    skill: "Programming (Python, R), machine learning algorithms, data analysis, knowledge of energy systems, problem-solving",
    potentialTransitionRoles: "Data Scientist, Digital Transformation Manager, Software Developer, Machine Learning Engineer"
  },
  {
    jobR: "Business Development Manager",
    sector: "Finance and Investment",
    jobD: "Identifies and pursues new business opportunities, develops strategic partnerships, and expands the company's market presence.",
    skill: "Strategic planning, networking, negotiation skills, market analysis, communication",
    potentialTransitionRoles: "Sales Director, Marketing Manager, Strategic Partnerships Manager, Sales Engineer, Renewable Energy Project Developer"
  },
  {
    jobR: "Carbon Capture Engineer",
    sector: "Industrial Processes and Decarbonization",
    jobD: "Develops and implements technologies for capturing carbon dioxide emissions from industrial processes and power generation, contributing to emission reduction goals.",
    skill: "Chemical engineering, process design, knowledge of CCUS technologies, problem-solving, project management",
    potentialTransitionRoles: "Petroleum Engineer, Chemical Engineer, Environmental Engineer, Sustainability Consultant"
  },
  {
    jobR: "Carbon Trading Specialist",
    sector: "Finance and Investment",
    jobD: "Facilitates the buying and selling of carbon credits and allowances, ensuring compliance with environmental regulations and maximizing financial returns.",
    skill: "Understanding of carbon markets, negotiation skills, regulatory knowledge, analytical abilities",
    potentialTransitionRoles: "Sustainability Consultant, Environmental Compliance Officer, Green Finance Manager"
  },
  {
    jobR: "Chemical Engineer",
    sector: "Industrial Processes and Decarbonization, Hydrogen Economy",
    jobD: "Designs and optimizes chemical processes for industrial applications, including CCUS technologies and hydrogen production methods like electrolysis.",
    skill: "Process design, thermodynamics, reaction engineering, safety protocols, environmental regulations",
    potentialTransitionRoles: "Hydrogen Systems Engineer, Environmental Engineer, Carbon Capture Engineer"
  },
  {
    jobR: "Civil Engineer",
    sector: "Renewable Energy Generation, Built Environment",
    jobD: "Plans, designs, and oversees construction of infrastructure projects, including foundations for wind turbines, solar farms, and sustainable building structures.",
    skill: "Structural analysis, project management, environmental regulations, geotechnical knowledge, CAD proficiency",
    potentialTransitionRoles: "Sustainable Urban Planner, Renewable Energy Project Manager"
  },
  {
    jobR: "Climate Scientist",
    sector: "Environmental Management and Sustainability",
    jobD: "Studies the Earth's climate system, analyzes climate data, and models climate change impacts to inform policy and mitigation strategies.",
    skill: "Climate modeling, data analysis, statistical methods, programming (Python, R), knowledge of atmospheric sciences",
    potentialTransitionRoles: "Environmental Policy Analyst, Environmental Scientist, Sustainability Consultant, Data Scientist"
  },
  {
    jobR: "Community Engagement Officer",
    sector: "Community and Stakeholder Engagement",
    jobD: "Works with communities and stakeholders to build relationships, address concerns, and foster support for organizational projects and initiatives.",
    skill: "Communication, cultural sensitivity, conflict resolution, relationship building",
    potentialTransitionRoles: "Community Engagement Manager, Public Relations Specialist, CSR Manager, Outreach Coordinator"
  }
];

// suppressMovable: true to prevent column from being moved
// filter: 'agTextColumnFilter' to enable text filter for the column
const SampleColumnDefs = [
  { headerName: "Job Role", field: "jobR", filter: 'agTextColumnFilter', suppressMovable:true },
  { headerName: "Sector", field: "sector", filter: 'agTextColumnFilter', suppressMovable:true },
  { headerName: "Job Description", field: "jobD", filter: 'agTextColumnFilter', suppressMovable:true },
  { headerName: "Skill Required", field: "skill", filter: 'agTextColumnFilter', suppressMovable:true },
  { headerName: "Potential Transition Roles", field: "potentialTransitionRoles", filter: 'agTextColumnFilter', suppressMovable:true }
];

export { SampleRowData, SampleColumnDefs };