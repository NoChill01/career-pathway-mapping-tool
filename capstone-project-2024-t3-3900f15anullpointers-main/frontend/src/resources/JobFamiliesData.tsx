
const JobFamiliesRowData = [

  {
    jobFamilyName: "Stakeholder Relations",
    description: "",
    functionalAreas: "Community Engagement",
    relevantJobRoles: "Community Engagement Officer, Public Relations Specialist, Outreach Coordinator"
  },

  {
    jobFamilyName: "Social Impact Assessment",
    description: "",
    functionalAreas: "Community Engagement",
    relevantJobRoles: "Community Liaison Officer, Outreach Coordinator"
  },

  {
    jobFamilyName: "Community Development and Liaison",
    description: "",
    functionalAreas: "Community Engagement",
    relevantJobRoles: "Community Liaison Officer, Outreach Coordinator"
  },

  {
    jobFamilyName: "Curriculum Design and Development",
    description: "",
    functionalAreas: "Education and Outreach",
    relevantJobRoles: "Curriculum Developer, Energy Educator"
  },

  {
    jobFamilyName: "Public Education",
    description: "",
    functionalAreas: "Education and Outreach",
    relevantJobRoles: "Outreach Coordinator"
  },

  {
    jobFamilyName: "Training Coordination",
    description: "",
    functionalAreas: "Education and Outreach",
    relevantJobRoles: "Training Program Manager"
  },

  {
    jobFamilyName: "Teaching and Instruction",
    description: "",
    functionalAreas: "Education and Outreach",
    relevantJobRoles: "Energy Educator"
  },

  {
    jobFamilyName: "Electrical Engineering",
    description: "",
    functionalAreas: "Engineering",
    relevantJobRoles: "Electrical Engineer, Energy Storage Engineer, Smart Grid Specialist"
  },

  {
    jobFamilyName: "Mechanical Engineering",
    description: "",
    functionalAreas: "Engineering",
    relevantJobRoles: "Mechanical Engineer, Geothermal Engineer"
  },

  {
    jobFamilyName: "Civil Engineering",
    description: "",
    functionalAreas: "Engineering",
    relevantJobRoles: "Civil Engineer"
  },

  {
    jobFamilyName: "Chemical Engineering",
    description: "",
    functionalAreas: "Engineering",
    relevantJobRoles: "Chemical Engineer, Hydrogen Systems Engineer, Carbon Capture Engineer"
  },

  {
    jobFamilyName: "Environmental Engineering",
    description: "",
    functionalAreas: "Engineering",
    relevantJobRoles: "Environmental Engineer"
  },

  {
    jobFamilyName: "AI and Software Engineering",
    description: "",
    functionalAreas: "Engineering",
    relevantJobRoles: "AI Engineer in Energy Systems"
  },

  {
    jobFamilyName: "Nuclear Engineering",
    description: "",
    functionalAreas: "Engineering",
    relevantJobRoles: "Nuclear Engineer"
  },

  {
    jobFamilyName: "Renewable Energy Engineering",
    description: "",
    functionalAreas: "Engineering",
    relevantJobRoles: "Renewable Energy Engineer"
  },

];

// Column definitions with corresponding headers and fields
const JobFamiliesColumnDefs = [
  { headerName: "Job Family Name", field: "jobFamilyName", filter: 'agTextColumnFilter', suppressMovable: true },
  { headerName: "Description", field: "description", filter: 'agTextColumnFilter', suppressMovable: true },
  { headerName: "Functional Areas", field: "functionalAreas", filter: 'agTextColumnFilter', suppressMovable: true },
  { headerName: "Relevant Job Roles", field: "relevantJobRoles", filter: 'agTextColumnFilter', suppressMovable: true }
];

export { JobFamiliesRowData, JobFamiliesColumnDefs };
