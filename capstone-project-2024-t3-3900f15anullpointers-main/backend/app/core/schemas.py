from pydantic import BaseModel

# Models for the database schemas

# Model for skills
class SkillBase(BaseModel):
    SKILL_NAME: str
    SKILL_DESC: str


class Skill(SkillBase):
    SKILL_ID: int

    class Config:
        orm_mode = True

# Model for subsector
class SubsectorBase(BaseModel):
    SUBSECTOR_NAME: str
    SUBSECTOR_DESC: str
    SECTOR: list[str]
    JOB_ROLES: list[str]


class Subsector(SubsectorBase):
    SUBSECTOR_ID: int

    class Config:
        orm_mode = True

#Model for sector
class SectorBase(BaseModel):
    SECTOR_NAME: str
    SECTOR_DESC: str
    SUBSECTORS: list[str]
    JOB_ROLES: list[str]


class Sector(SectorBase):
    SECTOR_ID: int

    class Config:
        orm_mode = True

#Model for job role
class JobRoleBase(BaseModel):
    JOB_TITLE: str
    SECTORS: list[str]
    SUBSECTORS: list[str]
    FUNCTIONAL_AREAS: list[str]
    FAMILIES: list[str]
    JOB_KEYWORDS: str
    JOB_TYPE: str
    JOB_DEMAND: str
    JOB_DESC: str
    SKILLS: list[str]
    RELATED_TECH_TOOLS: str
    POTENTIAL_TRANSITION_ROLES: str
    POTENTIAL_TRANSITION_JOBS: list[str]
    REQUIRED_RESKILL_UPSKILL: str
    APPROVAL_STATUS: int


class JobRole(JobRoleBase):
    JOB_ID: int

    class Config:
        orm_mode = True

#Model for job skill mapping
class JobSkillMapping(BaseModel):
    JOB_ID: int
    SKILL_ID: int

#Model for functional area
class FunctionalAreaBase(BaseModel):
    JOB_FUNC_AREA_NAME: str
    JOB_FUNC_AREA_DESC: str
    JOBFAM: list[str]
    JOB_ROLES: list[str]


class FunctionalArea(FunctionalAreaBase):
    JOB_FUNC_AREA_ID: int

    class Config:
        orm_mode = True

#Model for job family
class JobFamBase(BaseModel):
    JOB_FAM_NAME: str
    JOB_FAM_DESC: str
    FUNCAREA: list[str]
    JOB_ROLES: list[str]


class JobFam(JobFamBase):
    JOB_FAM_ID: int

    class Config:
        orm_mode = True

#Model for demand
class DemandBase(BaseModel):
    CURRENT_DEMAND_DESC: str


class Demand(DemandBase):
    CURR_DEMAND_ID: int

    class Config:
        orm_mode = True

#Model for job type
class JobtypeBase(BaseModel):
    JOB_TYPE_DESC: str


class Jobtype(JobtypeBase):
    JOB_TYPE_ID: int

    class Config:
        orm_mode = True

#Model for job demand 
class DemandBase(BaseModel):
    CURRENT_DEMAND_DESC: str


class Demand(DemandBase):
    CURR_DEMAND_ID: int

    class Config:
        orm_mode = True


class JobtypeBase(BaseModel):
    JOB_TYPE_DESC: str

#Model for job type
class Jobtype(JobtypeBase):
    JOB_TYPE_ID: int

    class Config:
        orm_mode = True
class WebScraperRequest(BaseModel):
    NUM_PAGES: int
    SIMILARITY_THRESHOLD: float
