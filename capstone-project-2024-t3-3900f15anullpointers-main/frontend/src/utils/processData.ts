type DataProcessor = (data: any) => any;

const sectorProcessor: DataProcessor = (data) => ({
    SECTOR_NAME: data.Name,
    SIMILARITY_SCORE: data.Similarity_Score,
    SECTOR_DESC: data.Description,
    SUBSECTORS: data.Related_Sub_Sectors ? data.Related_Sub_Sectors.split(' | ') : [],
    JOB_ROLES: data.Related_Job_Roles ? data.Related_Job_Roles.split(' | ') : [],
    MOST_SIMILAR_SECTOR: data.Most_Similar_Sector,
    MOST_SIMILAR_SECTOR_NAME: data.MOST_SIMILAR_SECTOR_NAME,
});

const subsectorProcessor: DataProcessor = (data) => ({
    SUBSECTOR_NAME: data.Name,
    SIMILARITY_SCORE: data.Similarity_Score,
    SUBSECTOR_DESC: data.Description,
    SECTOR: data.Related_Sectors ? data.Related_Sectors.split(' | ') : [],
    JOB_ROLES: data.Related_Job_Roles ? data.Related_Job_Roles.split(' | ') : [],
    MOST_SIMILAR_SUBSECTOR: data.Most_Similar_Subsector,
    MOST_SIMILAR_SUBSECTOR_NAME: data.MOST_SIMILAR_SUBSECTOR_NAME,
});

const jobRoleProcessor: DataProcessor = (data) => ({
    JOB_TITLE: data.Job_Title,
    SECTORS: data.Sectors ? data.Sectors.split(' | ') : [],
    SUBSECTORS: data.Sub_Sectors ? data.Sub_Sectors.split(' | ') : [],
    FUNCTIONAL_AREAS: data.Functional_Areas ? data.Functional_Areas.split(' | ') : [],
    FAMILIES: data.Job_Family ? data.Job_Family.split(' | ') : [],
    JOB_KEYWORDS: data.Keywords,
    JOB_TYPE: data.Job_Type,
    JOB_DEMAND: data.Demand_Status,
    JOB_DESC: data.Job_Description,
    SKILLS: data.Skills_And_Competencies ? data.Skills_And_Competencies.split(' | ') : [],
    RELATED_TECH_TOOLS: data.Related_Technologies_And_Tools,
    POTENTIAL_TRANSITION_ROLES: data.Potential_Transition_Roles,
    POTENTIAL_TRANSITION_JOBS: data.Potential_Transition_Roles_LINK ? data.Potential_Transition_Roles_LINK.split(' | ') : [],
    REQUIRED_RESKILL_UPSKILL: data.Reskilling_Upskilling,
    APPROVAL_STATUS: data.Approval_Status,
    SIMILARITY_SCORE: data.Similarity_Score,
    MOST_SIMILAR_JOB: data.MOST_SIMILAR_JOB,
    MOST_SIMILAR_JOB_TITLE: data.MOST_SIMILAR_JOB_TITLE,
});

const jobFamiliesProcessor: DataProcessor = (data) => ({
    JOB_FAM_NAME: data.Name,
    SIMILARITY_SCORE: data.Similarity_Score,
    JOB_FAM_DESC: data.Description,
    FUNCAREA: data.Related_Functional_Areas ? data.Related_Functional_Areas.split(' | ') : [],
    JOB_ROLES: data.Related_Job_Roles ? data.Related_Job_Roles.split(' | ') : [],
    MOST_SIMILAR_JOB_FAMILY: data.Most_Similar_Family,
    MOST_SIMILAR_JOB_FAMILY_NAME: data.MOST_SIMILAR_FAMILY_NAME,
});

const functionalareasProcessor: DataProcessor = (data) => ({
    JOB_FUNC_AREA_NAME: data.Name,
    SIMILARITY_SCORE: data.Similarity_Score,
    JOB_FUNC_AREA_DESC: data.Description,
    JOBFAM: data.Related_Job_Families ? data.Related_Job_Families.split(' | ') : [],
    JOB_ROLES: data.Related_Job_Roles ? data.Related_Job_Roles.split(' | ') : [],
    MOST_SIMILAR_JOB_FUNC_AREA: data.Most_Similar_Functional_Area,
    MOST_SIMILAR_JOB_FUNC_AREA_NAME: data.MOST_SIMILAR_FUNCTIONAL_AREA_NAME,
})

const skillsProcessor: DataProcessor = (data) => ({
    SKILL_NAME: data.Name,
    SKILL_DESC: data.Description,
});

const jobTypeProcessor: DataProcessor = (data) => ({
    JOB_TYPE_DESC: data.Name
});

const jobDemandProcessor: DataProcessor = (data) => ({
    CURRENT_DEMAND_DESC: data.Name
});

const processors: { [key: string]: DataProcessor } = {
    sector: sectorProcessor,
    sectors: sectorProcessor,
    subsector: subsectorProcessor,
    subsectors: subsectorProcessor,
    jobrole: jobRoleProcessor,
    jobroles: jobRoleProcessor,
    jobfamily: jobFamiliesProcessor,
    jobfamilies: jobFamiliesProcessor,
    functionalareas: functionalareasProcessor,
    functionalarea: functionalareasProcessor,
    skill: skillsProcessor,
    skills: skillsProcessor,
    jobtype: jobTypeProcessor,
    jobtypes: jobTypeProcessor,
    jobdemand: jobDemandProcessor,
    jobdemands: jobDemandProcessor,
    // Add more processors here as needed
};

// this function processes the given data based on the selected category
export const processData = (data: any, type: string) => {
    const processor = processors[type];
    if (!processor) {
        throw new Error(`No processor found for type: ${type}`);
    }
    return processor(data);
};