import mysql.connector


def readJobRolesTable():
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="nullpointers"
    )

    mycursor = mydb.cursor()
    mycursor.execute("USE npdb")
    
    db = mycursor.execute(
        """
        SELECT 
            job_roles.JOB_TITLE AS Job_Title, 
            group_concat(distinct sector.SECTOR_NAME SEPARATOR  ' | ') AS Sectors, 
            group_concat(distinct subsector.SUBSECTOR_NAME SEPARATOR  ' | ') AS Sub_Sectors, 
            group_concat(distinct job_family.JOB_FAM_NAME SEPARATOR  ' | ') AS Job_Family,
            group_concat(distinct functional_area.JOB_FUNC_AREA_NAME SEPARATOR  ' | ') AS Funtional_AreAS, 
            job_roles.JOB_KEYWORDS AS Keywords,
            job_type.JOB_TYPE_DESC AS Job_Type,
            current_demand.CURRENT_DEMAND_DESC AS Demand_Status,
            job_roles.JOB_DESC AS Job_Description,
            group_concat(distinct skills.SKILL_NAME SEPARATOR  ' | ') AS Skills_And_Competencies,
            job_roles.RELATED_TECH_TOOL AS Related_Technologies_And_Tools,
            job_roles.POTENTIAL_TRANSITION_ROLES AS Potential_Transition_Roles,
            group_concat(distinct jr_2.JOB_TITLE SEPARATOR  ' | ') AS Potential_Transition_Roles_LINK,
            job_roles.REQUIRED_RESKILL_UPSKILL AS Reskilling_Upskilling
        FROM 
            job_roles
        left JOIN 
            sector_job_mapping ON (sector_job_mapping.JOB_ID = job_roles.JOB_ID)
        left JOIN 
            sector ON (sector.SECTOR_ID = sector_job_mapping.SECTOR_ID)
        left JOIN 
            subsector_job_mapping ON (subsector_job_mapping.JOB_ID = job_roles.JOB_ID)
        left JOIN 
            subsector ON (subsector.SUBSECTOR_ID = subsector_job_mapping.SUBSECTOR_ID)
        left JOIN 
            job_fam_job_role_mapping ON (job_fam_job_role_mapping.JOB_NAME_ID = job_roles.JOB_ID)
        left JOIN 
            job_family ON (job_family.JOB_FAM_ID = job_fam_job_role_mapping.FAMILY_ID)
        left JOIN 
            job_func_job_role_mapping ON (job_func_job_role_mapping.JOB_ID = job_roles.JOB_ID)
        left JOIN 
            functional_area ON (functional_area.JOB_FUNC_AREA_ID = job_func_job_role_mapping.FUNC_ID)
        left JOIN
            job_type ON (job_type.JOB_TYPE_ID = job_roles.JOB_TYPE_ID)
        left JOIN 
            current_demand ON (current_demand.CURR_DEMAND_ID = job_roles.JOB_DEMAND_ID)
        left JOIN
            job_skill_mapping ON (job_skill_mapping.JOB_ID = job_roles.JOB_ID)
        left JOIN
            skills ON (skills.SKILL_ID = job_skill_mapping.SKILL_ID)
        left JOIN 
            transition_roles ON (transition_roles.FROM_JOB_ID = job_roles.JOB_ID)
        left JOIN
            job_roles AS jr_2 ON (jr_2.JOB_ID = transition_roles.TO_JOB_ID)
        where
            job_roles.APPROVAL_STATUS = 1
        group by
            job_roles.JOB_ID;
        """)
    mydb.commit()

    # Close the mydb
    if mydb.is_connected():
        mycursor.close()
        mydb.close()
    return db

def readSectorTable():
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="nullpointers"
    )

    mycursor = mydb.cursor()
    mycursor.execute("USE npdb")
    
    db = mycursor.execute(
        """
        SELECT
            sector.SECTOR_NAME AS Name,
            group_concat(distinct subsector.SUBSECTOR_NAME SEPARATOR ' | ') AS Related_Sub_Sectors,
            sector.SECTOR_DESC AS Description,
            group_concat(distinct job_roles.JOB_TITLE SEPARATOR ' | ') AS Related_Job_Roles
        FROM
            sector
        left JOIN
            sector_subsector_mapping on (sector_subsector_mapping.SECTOR_ID = sector.SECTOR_ID)
        left JOIN
            subsector on (subsector.SUBSECTOR_ID = sector_subsector_mapping.SUBSECTOR_ID)
        left JOIN
            sector_job_mapping on (sector_job_mapping.SECTOR_ID = sector.SECTOR_ID)
        left JOIN
            job_roles on (job_roles.JOB_ID = sector_job_mapping.JOB_ID)
        GROUP BY
            sector.SECTOR_ID;
        """)
    mydb.commit()

    # Close the mydb
    if mydb.is_connected():
        mycursor.close()
        mydb.close()
    return db

def readSubSectorTable():
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="nullpointers"
    )

    mycursor = mydb.cursor()
    mycursor.execute("USE npdb")
    
    db = mycursor.execute(
        """
        SELECT
            subsector.SUBSECTOR_NAME AS Name,
            group_concat(distinct sector.SECTOR_NAME SEPARATOR ' | ') AS Related_Sectors,
            subsector.SUBSECTOR_DESC AS Description,
            group_concat(distinct job_roles.JOB_TITLE SEPARATOR ' | ') AS Related_Job_Roles
        FROM
            subsector
        JOIN
            sector_subsector_mapping on (sector_subsector_mapping.SUBSECTOR_ID = subsector.SUBSECTOR_ID)
        JOIN
            sector on (sector.SECTOR_ID = sector_subsector_mapping.SECTOR_ID)
        JOIN
            subsector_job_mapping on (subsector_job_mapping.SUBSECTOR_ID = subsector.SUBSECTOR_ID)
        JOIN
            job_roles on (job_roles.JOB_ID = subsector_job_mapping.JOB_ID)
        GROUP BY
            subsector.SUBSECTOR_ID;
        """)
    mydb.commit()

    # Close the mydb
    if mydb.is_connected():
        mycursor.close()
        mydb.close()
    return db

def readJobFamilyTable():
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="nullpointers"
    )

    mycursor = mydb.cursor()
    mycursor.execute("USE npdb")
    
    db = mycursor.execute(
        """
        SELECT
            job_family.JOB_FAM_NAME AS Name,
            group_concat(distinct functional_area.JOB_FUNC_AREA_NAME SEPARATOR ' | ') AS Related_Functional_Areas,
            job_family.JOB_FAM_DESC AS Description,
            group_concat(distinct job_roles.JOB_TITLE SEPARATOR ' | ') AS Related_Job_Roles
        FROM
            job_family
        left JOIN
            job_fam_func_mapping on (job_fam_func_mapping.JOB_FAM_ID = job_family.JOB_FAM_ID)
        left JOIN
            functional_area on (functional_area.JOB_FUNC_AREA_ID = job_fam_func_mapping.JOB_FUNC_AREA_ID)
        left JOIN
            job_fam_job_role_mapping on (job_fam_job_role_mapping.FAMILY_ID = job_family.JOB_FAM_ID)
        left JOIN
            job_roles on (job_roles.JOB_ID = job_fam_job_role_mapping.JOB_NAME_ID)
        GROUP BY
            job_family.JOB_FAM_ID;
        """)
    mydb.commit()

    # Close the mydb
    if mydb.is_connected():
        mycursor.close()
        mydb.close()
    return db

def readFunctionalAreaTable():
    mydb = mysql.connector.connect(
        host="localhost",
        user="root",
        passwd="nullpointers"
    )

    mycursor = mydb.cursor()
    mycursor.execute("USE npdb")
    
    db = mycursor.execute(
        """
        SELECT
            functional_area.JOB_FUNC_AREA_NAME AS Name,
            group_concat(distinct job_family.JOB_FAM_NAME SEPARATOR ' | ') AS Related_Job_Families,
            functional_area.JOB_FUNC_AREA_DESC AS Description,
            group_concat(distinct job_roles.JOB_TITLE SEPARATOR ' | ') AS Related_Job_Roles
        FROM
            functional_area
        left JOIN
            job_fam_func_mapping on (job_fam_func_mapping.JOB_FUNC_AREA_ID = functional_area.JOB_FUNC_AREA_ID)
        left JOIN
            job_family on (job_family.JOB_FAM_ID = job_fam_func_mapping.JOB_FAM_ID)
        left JOIN
            job_func_job_role_mapping on (job_func_job_role_mapping.FUNC_ID = functional_area.JOB_FUNC_AREA_ID)
        left JOIN
            job_roles on (job_roles.JOB_ID = job_func_job_role_mapping.JOB_ID)
        GROUP BY
            functional_area.JOB_FUNC_AREA_ID;
        """)
    mydb.commit()

    # Close the mydb
    if mydb.is_connected():
        mycursor.close()
        mydb.close()
    return db