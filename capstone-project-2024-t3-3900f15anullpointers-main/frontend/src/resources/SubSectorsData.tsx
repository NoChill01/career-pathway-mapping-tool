
const SubSectorRowData = [

  {
    subsectorName: "Environmental Law",
    upperLevel: "Policy, Regulation, and Governance",
    description: "Addresses legal frameworks that govern the impact of energy activities on the environment, including legislation related to pollution control, resource conservation, and environmental justice.",
    relevantJobRoles: ""
  },

  {
    subsectorName: "Industrial Energy Efficiency",
    upperLevel: "Energy Efficiency",
    description: "Aims to enhance energy use in industrial processes by implementing advanced technologies, optimizing operations, and recovering waste energy, leading to cost savings and reduced environmental impact.",
    relevantJobRoles: ""
  },

  {
    subsectorName: "Data Analytics",
    upperLevel: "Digitalization and Smart Technologies",
    description: "Analyzes large volumes of data from various sources to extract actionable insights, inform strategic decisions, and drive innovation in energy services and technologies.",
    relevantJobRoles: "Data Scientist, Data Analyst"
  },

  {
    subsectorName: "Automation and Robotics",
    upperLevel: "Digitalization and Smart Technologies",
    description: "Applies automated systems and robotic technologies to perform tasks in energy production, distribution, and maintenance, improving safety, precision, and operational efficiency.",
    relevantJobRoles: ""
  },

  {
    subsectorName: "Carbon Capture, Utilization, and Storage",
    upperLevel: "Industrial Processes and Decarbonization",
    description: "Captures carbon dioxide emissions from industrial sources and either stores it underground or utilizes it in products, contributing to emission reductions and supporting climate goals.",
    relevantJobRoles: "Chemical Engineer, Carbon Capture Engineer"
  },

  {
    subsectorName: "Community Development",
    upperLevel: "Community and Stakeholder Engagement",
    description: "Collaborating with local communities to support economic growth, social well-being, and environmental sustainability, often through initiatives that provide jobs, education, and infrastructure improvements.",
    relevantJobRoles: "Community Liaison Officer"
  },

  {
    subsectorName: "Internet of Things (IoT)",
    upperLevel: "Digitalization and Smart Technologies",
    description: "Connects devices, sensors, and systems across the energy infrastructure, enabling real-time data collection, monitoring, and control to enhance efficiency and responsiveness.",
    relevantJobRoles: "IoT Specialist"
  },

  {
    subsectorName: "Wind Energy",
    upperLevel: "Renewable Energy Generation",
    description: "Converts kinetic energy from wind into electricity using wind turbines, including both onshore installations located on land and offshore systems situated in bodies of water to capture stronger and more consistent winds.",
    relevantJobRoles: "Electrical Engineer, Mechanical Engineer, Civil Engineer, Renewable Energy Engineer, Wind Turbine Technician, Renewable Energy Plant Operator, Field Technician, Renewable Energy Project Developer"
  },

  {
    subsectorName: "Fossil Fuels",
    upperLevel: "Non-Renewable Energy Generation",
    description: "Covers exploration, extraction, processing, and distribution of oil, natural gas, and coal.",
    relevantJobRoles: "Petroleum Engineer, Drilling Engineer, Non-Renewable Plant Operator, Refinery Operator"
  },

];

// Column definitions with corresponding headers and fields
const SubSectorColumnDefs = [
  { headerName: "Subsector Name", field: "subsectorName", filter: 'agTextColumnFilter', suppressMovable: true },
  { headerName: "Upper Level", field: "upperLevel", filter: 'agTextColumnFilter', suppressMovable: true },
  { headerName: "Description", field: "description", filter: 'agTextColumnFilter', suppressMovable: true },
  { headerName: "Relevant Job Roles", field: "relevantJobRoles", filter: 'agTextColumnFilter', suppressMovable: true }
];

export { SubSectorRowData, SubSectorColumnDefs };
