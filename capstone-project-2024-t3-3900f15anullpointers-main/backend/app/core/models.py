

from fastapi import Body
from pydantic import BaseModel
from sqlalchemy import Column, Float, ForeignKey, Integer, String, Table
from sqlalchemy.orm import relationship
from sqlalchemy.dialects.mysql import TINYINT
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()
metadata = Base.metadata

# Models for the database

# Model for demand
class CURRENTDEMAND(Base):
    __tablename__ = 'CURRENT_DEMAND'

    CURR_DEMAND_ID = Column(Integer, primary_key=True)
    CURRENT_DEMAND_DESC = Column(String(2000), nullable=False)

# Model for functional area
class FUNCTIONALAREA(Base):
    __tablename__ = 'FUNCTIONAL_AREA'

    JOB_FUNC_AREA_ID = Column(Integer, primary_key=True)
    JOB_FUNC_AREA_NAME = Column(String(100), nullable=False, unique=True)
    JOB_FUNC_AREA_DESC = Column(String(2000), nullable=False)
    SIMILARITY_SCORE = Column(Float(asdecimal=True))
    MOST_SIMILAR_FUNCTIONAL_AREA = Column(Integer)

    JOB_ROLES = relationship('JOBROLE', secondary='JOB_FUNC_JOB_ROLE_MAPPING')
    JOBFAM = relationship(
        'JOBFAMILY', secondary='JOB_FAM_FUNC_MAPPING')

#Model for job family
class JOBFAMILY(Base):
    __tablename__ = 'JOB_FAMILY'

    JOB_FAM_ID = Column(Integer, primary_key=True)
    JOB_FAM_NAME = Column(String(100), nullable=False, unique=True)
    JOB_FAM_DESC = Column(String(2000), nullable=False)
    SIMILARITY_SCORE = Column(Float(asdecimal=True))
    MOST_SIMILAR_FAMILY = Column(Integer)

    FUNCTIONAL_AREA = relationship(
        'FUNCTIONALAREA', secondary='JOB_FAM_FUNC_MAPPING')
    JOB_ROLES = relationship('JOBROLE', secondary='JOB_FAM_JOB_ROLE_MAPPING')

# Model for job type
class JOBTYPE(Base):
    __tablename__ = 'JOB_TYPE'

    JOB_TYPE_ID = Column(Integer, primary_key=True)
    JOB_TYPE_DESC = Column(String(2000), nullable=False)

#Model for sector
class SECTOR(Base):
    __tablename__ = 'SECTOR'

    SECTOR_ID = Column(Integer, primary_key=True)
    SECTOR_NAME = Column(String(100), nullable=False, unique=True)
    SECTOR_DESC = Column(String(2000), nullable=False)
    SIMILARITY_SCORE = Column(Float(asdecimal=True))
    MOST_SIMILAR_SECTOR = Column(Integer)

    SUBSECTOR = relationship('SUBSECTOR', secondary='SECTOR_SUBSECTOR_MAPPING')
    JOB_ROLES = relationship('JOBROLE', secondary='SECTOR_JOB_MAPPING')

#Model for skill
class SKILL(Base):
    __tablename__ = 'SKILLS'

    SKILL_ID = Column(Integer, primary_key=True)
    SKILL_NAME = Column(String(100), nullable=False, unique=True)
    SKILL_DESC = Column(String(2000), nullable=False)

#Model for subsector
class SUBSECTOR(Base):
    __tablename__ = 'SUBSECTOR'

    SUBSECTOR_ID = Column(Integer, primary_key=True)
    SUBSECTOR_NAME = Column(String(100), nullable=False, unique=True)
    SUBSECTOR_DESC = Column(String(2000), nullable=False)
    SIMILARITY_SCORE = Column(Float(asdecimal=True))
    MOST_SIMILAR_SUBSECTOR = Column(Integer)

    SECTOR = relationship('SECTOR', secondary='SECTOR_SUBSECTOR_MAPPING')
    JOB_ROLES = relationship('JOBROLE', secondary='SUBSECTOR_JOB_MAPPING')

#Model for job skill mapping
t_JOB_FAM_FUNC_MAPPING = Table(
    'JOB_FAM_FUNC_MAPPING', metadata,
    Column('JOB_FAM_ID', ForeignKey('JOB_FAMILY.JOB_FAM_ID'),
           nullable=False, index=True),
    Column('JOB_FUNC_AREA_ID', ForeignKey(
        'FUNCTIONAL_AREA.JOB_FUNC_AREA_ID'), nullable=False, index=True)
)

#Model for job role
class JOBROLE(Base):
    __tablename__ = 'JOB_ROLES'

    JOB_ID = Column(Integer, primary_key=True)
    JOB_TITLE = Column(String(100), nullable=False)
    JOB_KEYWORDS = Column(String(2000))
    JOB_TYPE_ID = Column(ForeignKey('JOB_TYPE.JOB_TYPE_ID'),
                         nullable=False, index=True)
    JOB_DEMAND_ID = Column(ForeignKey(
        'CURRENT_DEMAND.CURR_DEMAND_ID'), nullable=False, index=True)
    JOB_DESC = Column(String(2000))
    RELATED_TECH_TOOL = Column(String(2000))
    POTENTIAL_TRANSITION_ROLES = Column(String(2000))
    REQUIRED_RESKILL_UPSKILL = Column(String(2000))
    APPROVAL_STATUS = Column(TINYINT, nullable=False)
    SIMILARITY_SCORE = Column(Float(asdecimal=True))
    MOST_SIMILAR_JOB = Column(Integer)

    CURRENT_DEMAND = relationship('CURRENTDEMAND')
    JOB_TYPE = relationship('JOBTYPE')
    SKILLS = relationship('SKILL', secondary='JOB_SKILL_MAPPING')
    SECTOR = relationship('SECTOR', secondary='SECTOR_JOB_MAPPING')
    SUBSECTOR = relationship('SUBSECTOR', secondary='SUBSECTOR_JOB_MAPPING')
    parents = relationship(
        'JOBROLE',
        secondary='TRANSITION_ROLES',
        primaryjoin='JOBROLE.JOB_ID == TRANSITION_ROLES.c.FROM_JOB_ID',
        secondaryjoin='JOBROLE.JOB_ID == TRANSITION_ROLES.c.TO_JOB_ID'
    )

#Model for login
class LOGIN(BaseModel):
    username: str
    password: str
    token: str

#Model for subsector mapping
t_SECTOR_SUBSECTOR_MAPPING = Table(
    'SECTOR_SUBSECTOR_MAPPING', metadata,
    Column('SECTOR_ID', ForeignKey('SECTOR.SECTOR_ID'),
           nullable=False, index=True),
    Column('SUBSECTOR_ID', ForeignKey(
        'SUBSECTOR.SUBSECTOR_ID'), nullable=False, index=True)
)

#Model for job family job role mapping
t_JOB_FAM_JOB_ROLE_MAPPING = Table(
    'JOB_FAM_JOB_ROLE_MAPPING', metadata,
    Column('FAMILY_ID', ForeignKey('JOB_FAMILY.JOB_FAM_ID'),
           nullable=False, index=True),
    Column('JOB_NAME_ID', ForeignKey(
        'JOB_ROLES.JOB_ID'), nullable=False, index=True)
)

#Model for job functional area mapping
t_JOB_FUNC_JOB_ROLE_MAPPING = Table(
    'JOB_FUNC_JOB_ROLE_MAPPING', metadata,
    Column('FUNC_ID', ForeignKey('FUNCTIONAL_AREA.JOB_FUNC_AREA_ID'),
           nullable=False, index=True),
    Column('JOB_ID', ForeignKey('JOB_ROLES.JOB_ID'), nullable=False, index=True)
)

#Model for job skill mapping
t_JOB_SKILL_MAPPING = Table(
    'JOB_SKILL_MAPPING', metadata,
    Column('JOB_ID', ForeignKey('JOB_ROLES.JOB_ID'),
           nullable=False, index=True),
    Column('SKILL_ID', ForeignKey('SKILLS.SKILL_ID'),
           nullable=False, index=True)
)


t_SECTOR_JOB_MAPPING = Table(
    'SECTOR_JOB_MAPPING', metadata,
    Column('SECTOR_ID', ForeignKey('SECTOR.SECTOR_ID'),
           nullable=False, index=True),
    Column('JOB_ID', ForeignKey('JOB_ROLES.JOB_ID'), nullable=False, index=True)
)


t_JOB_SIMILARITY_REPORTS = Table(
    'JOB_SIMILARITY_REPORTS', metadata,
    Column('JOB_1_ID', ForeignKey('JOB_ROLES.JOB_ID'),
           nullable=False, index=True),
    Column('JOB_2_ID', ForeignKey('JOB_ROLES.JOB_ID'),
           nullable=False, index=True),
    Column('SIMILARITY_SCORE', Float(asdecimal=True))
)

t_SECTOR_SIMILARITY_REPORTS = Table(
    'SECTOR_SIMILARITY_REPORTS', metadata,
    Column('SECTOR_1_ID', ForeignKey('SECTOR.SECTOR_ID'),
           nullable=False, index=True),
    Column('SECTOR_2_ID', ForeignKey('SECTOR.SECTOR_ID'),
           nullable=False, index=True),
    Column('SIMILARITY_SCORE', Float(asdecimal=True))
)

t_SUBSECTOR_SIMILARITY_REPORTS = Table(
    'SUBSECTOR_SIMILARITY_REPORTS', metadata,
    Column('SUBSECTOR_1_ID', ForeignKey('SUBSECTOR.SUBSECTOR_ID'),
           nullable=False, index=True),
    Column('SUBSECTOR_2_ID', ForeignKey('SUBSECTOR.SUBSECTOR_ID'),
           nullable=False, index=True),
    Column('SIMILARITY_SCORE', Float(asdecimal=True))
)

t_FAMILY_SIMILARITY_REPORTS = Table(
    'FAMILY_SIMILARITY_REPORTS', metadata,
    Column('FAMILY_1_ID', ForeignKey('JOB_FAMILY.JOB_FAM_ID'),
           nullable=False, index=True),
    Column('FAMILY_2_ID', ForeignKey('JOB_FAMILY.JOB_FAM_ID'),
           nullable=False, index=True),
    Column('SIMILARITY_SCORE', Float(asdecimal=True))
)

t_FUNCTIONAL_AREA_SIMILARITY_REPORTS = Table(
    'FUNCTIONAL_AREA_SIMILARITY_REPORTS', metadata,
    Column('FUNCTIONAL_AREA_1_ID', ForeignKey('FUNCTIONAL_AREA.JOB_FUNC_AREA_ID'),
           nullable=False, index=True),
    Column('FUNCTIONAL_AREA_2_ID', ForeignKey('FUNCTIONAL_AREA.JOB_FUNC_AREA_ID'),
           nullable=False, index=True),
    Column('SIMILARITY_SCORE', Float(asdecimal=True))
)

t_SUBSECTOR_JOB_MAPPING = Table(
    'SUBSECTOR_JOB_MAPPING', metadata,
    Column('SUBSECTOR_ID', ForeignKey(
        'SUBSECTOR.SUBSECTOR_ID'), nullable=False, index=True),
    Column('JOB_ID', ForeignKey('JOB_ROLES.JOB_ID'), nullable=False, index=True)
)


t_TRANSITION_ROLES = Table(
    'TRANSITION_ROLES', metadata,
    Column('FROM_JOB_ID', ForeignKey('JOB_ROLES.JOB_ID'),
           nullable=False, index=True),
    Column('TO_JOB_ID', ForeignKey('JOB_ROLES.JOB_ID'),
           nullable=False, index=True)
)
