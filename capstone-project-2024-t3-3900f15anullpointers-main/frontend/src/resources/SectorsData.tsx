
const SectorRowData = [
  {
    sectorName: "Built Environment",
    subSectors: "Sustainable Architecture, Urban Planning, Green Building Design, Retrofitting and Renovation",
    description: "Addresses energy use and efficiency in buildings and urban planning.",
    relevantJobRoles: "Civil Engineer, Construction Manager"
  },
  {
    sectorName: "Community and Stakeholder Engagement",
    subSectors: "Social License to Operate, Community Development, Public Relations, Corporate Social Responsibility (CSR), Marketing and Communications",
    description: "Involves engaging with communities and stakeholders affected by energy projects.",
    relevantJobRoles: "Community Engagement Officer, Public Relations Specialist, CSR Manager, Community Liaison Officer, Outreach Coordinator, Marketing Specialist, Customer Relationship Manager"
  },
  {
    sectorName: "Digitalization and Smart Technologies",
    subSectors: "Artificial Intelligence (AI), Machine Learning Applications, Data Analytics, Internet of Things (IoT), Automation and Robotics, Software Development and Data Management, Digital Strategy and Transformation",
    description: "Covers AI, IoT, data analytics, and other digital technologies applied in the energy sector.",
    relevantJobRoles: "AI Engineer in Energy Systems, Data Scientist, Software Developer, Data Analyst, Machine Learning Engineer, IoT Specialist, Digital Transformation Manager, Agile Project Manager, Maintenance Technician"
  },
  {
    sectorName: "Energy Efficiency",
    subSectors: "Building Energy Efficiency, Industrial Energy Efficiency, Energy Auditing, Energy Management Systems",
    description: "Focuses on technologies and practices that reduce energy consumption.",
    relevantJobRoles: "Energy Auditor"
  }
];

// Column definitions with corresponding headers and fields
const SectorColumnDefs = [
  { headerName: "Sector Name", field: "sectorName", filter: 'agTextColumnFilter', suppressMovable: true },
  { headerName: "Sub-Sectors", field: "subSectors", filter: 'agTextColumnFilter', suppressMovable: true },
  { headerName: "Description", field: "description", filter: 'agTextColumnFilter', suppressMovable: true },
  { headerName: "Relevant Job Roles", field: "relevantJobRoles", filter: 'agTextColumnFilter', suppressMovable: true }
];

export { SectorRowData, SectorColumnDefs };
