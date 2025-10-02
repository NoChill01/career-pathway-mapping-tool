
const FunctionalAreasRowData = [

  {
    functionalAreaName: "Engineering",
    description: "",
    jobFamilies: "Electrical Engineering, Mechanical Engineering, Civil Engineering, Chemical Engineering, Environmental Engineering, AI and Software Engineering, Petroleum Engineering, Nuclear Engineering, Renewable Energy Engineering",
    relevantJobRoles: "Electrical Engineer, Mechanical Engineer, Civil Engineer, Chemical Engineer, Petroleum Engineer, Drilling Engineer, Environmental Engineer, Nuclear Engineer, Renewable Energy Engineer, Hydrogen Systems Engineer, AI Engineer in Energy Systems, and others"
  },

  {
    functionalAreaName: "Science and Research",
    description: "",
    jobFamilies: "Energy Research, Environmental Science, Data Science, Materials Science, Climate Science",
    relevantJobRoles: "Environmental Scientist, Materials Scientist, Data Scientist, Cybersecurity Specialist, Machine Learning Engineer, IoT Specialist, Digital Transformation Manager"
  },

  {
    functionalAreaName: "Information Technology",
    description: "",
    jobFamilies: "Software Development, Cybersecurity, Data Analysis, IoT Systems, Machine Learning Engineering, Digital Strategy Management",
    relevantJobRoles: "Software Developer, Data Analyst, Cybersecurity Specialist, Machine Learning Engineer, IoT Specialist, Digital Transformation Manager"
  },

  {
    functionalAreaName: "Operations and Maintenance",
    description: "",
    jobFamilies: "Operation Assessment, Maintenance Services, Grid Operations, Systems Control, Field Services, Plant Operations, Installation Services",
    relevantJobRoles: "Wind Turbine Technician, Solar PV Installer, Nuclear Reactor Operator, Renewable Energy Plant Operator, Non-Renewable Plant Operator, Field Technician, Maintenance Technician, Grid Operator, Energy Auditor, Refinery Operator"
  },

  {
    functionalAreaName: "Project Management",
    description: "",
    jobFamilies: "Project Planning and Development, Construction Management, Operations Management",
    relevantJobRoles: "Project Manager, Construction Manager, Renewable Energy Project Developer, Operations Manager, Agile Project Manager"
  },

];

// Column definitions with corresponding headers and fields
const FunctionalAreasColumnDefs = [
  { headerName: "Functional Area Name", field: "functionalAreaName", filter: 'agTextColumnFilter', suppressMovable: true },
  { headerName: "Description", field: "description", filter: 'agTextColumnFilter', suppressMovable: true },
  { headerName: "Job Families", field: "jobFamilies", filter: 'agTextColumnFilter', suppressMovable: true },
  { headerName: "Relevant Job Roles", field: "relevantJobRoles", filter: 'agTextColumnFilter', suppressMovable: true }
];

export { FunctionalAreasRowData, FunctionalAreasColumnDefs };
