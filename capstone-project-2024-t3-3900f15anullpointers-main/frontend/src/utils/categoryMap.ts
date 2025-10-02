// maps the categories keys to their respective display titles
export const categoryTitleMap: { [key: string]: string } = {
    sectors: "Sector",
    subsectors: "Subsector",
    jobroles: "Job Role",
    functionalareas: "Functional Area",
    jobfamilies: "Job Family",
    skills: "Skill",
    jobtypes: "Job Type",
    jobdemands: "Job Demand",
    pendings: "Pending Job Roles"
};

// maps the categories keys to their respective url paths
export const categoryURLMap: { [key: string]: string } = {
    jobroles: 'jobroles',
    sectors: 'sectors',
    subsectors: 'subsectors',
    functionalareas: 'func_area',
    skills: 'skills',
    jobfamilies: 'jobfamily',
    jobtypes: 'jobtype',
    jobdemands: 'demand'
};

// maps the categories keys to their respective api endpoints
export const categoryTableEndpoints: { [key: string]: string } = {
    'sectors': 'sectors/view',
    'subsectors': 'subsectors/view',
    'functionalareas': 'func_area/view',
    'jobfamilies': 'jobfamily/view',
    'jobroles': 'jobroles/view',
    'pendings': 'jobroles/view/false',
    'jobdemands': 'demand',
    'jobtypes': 'jobtype',
    'skills': 'skills',
};

