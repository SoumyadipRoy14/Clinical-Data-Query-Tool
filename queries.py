# queries.py
QUERIES = {
    "MD_STUDY_SITE": """
        SELECT
            s_studysiteid AS identifier,
            sstudyid AS studyid,
            studysitedesc AS siteid,
            u_ctmssitestatus AS ctmssitestatus,
            u_ctmscountrycode AS ctmscountrycode,
            createdt,
            moddt
        FROM s_studysite
        WHERE activeflag = 'Y'
        ORDER BY sstudyid, studysitedesc;
    """,
    "MD_STUDY_VISIT_TIMEPOINT": """
        SELECT
            s_clinicaleventid AS identifier,
            sstudyid AS studyid,
            clinicaleventdesc AS visit_name,
            u_timepoint AS timepoint,
            usersequence,
            createdt,
            moddt
        FROM s_clinicalevent
        WHERE activeflag = 'Y'
        ORDER BY sstudyid, auditsequence;
    """,
    "MD_STUDY_INTENDED_USE": """
        SELECT
            s_restrictclassid AS identifier,
            sstudyid AS studyid,
            restrictclassdesc AS intended_use,
            createdt,
            moddt
        FROM s_restrictclass
        WHERE activeflag = 'Y'
        ORDER BY sstudyid, restrictclassdesc;
    """,
    "MD_STUDY_SAMPLETYPE": """
        SELECT
            s_studyid AS studyid,
            sampletype AS sampletypeid,
            createdt,
            moddt
        FROM u_studysampletype
        ORDER BY s_studyid, sampletype;
    """,
    "MD_STUDY_DEPARTMENT": """
        SELECT
            departmentid AS departmentid,
            departmentdesc AS description,
            createdt,
            moddt
        FROM department
        WHERE activeflag = 'Y'
        ORDER BY departmentid, departmentdesc;
    """
}