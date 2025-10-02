import ExpandedViewRender from "../components/renders/ExpandedViewRender";
import React from "react";
import { CustomCellRendererProps } from "ag-grid-react";
import { CellClassRules } from "ag-grid-community";

// defines each of the column for every table based on the currently selected category
const columnModel = (
  category: string,
  onExpandedViewClick: (id: string) => void
) => {
  // pass the onExpandedViewClick function to the ExpandedViewRender component
  const renderExpandedView = (
    params: CustomCellRendererProps & { data: { ID: string } }
  ) => {
    return React.createElement(ExpandedViewRender, {
      ...params,
      onExpandedViewClick,
    });
  };

    const createColumn = (headerName: string, field: string, width?: number, canExpand: boolean = true) => ({
        headerName: headerName,
        field: field,
        resizable: true,
        filter: true,
        headerClass: 'custom-header-column',
        ...(canExpand && { cellRenderer: renderExpandedView }),
        ...(width && { width: width })
    });

    const similarityScoreCellClassRules: CellClassRules = {
        'Green-Cell': (params) => params.value !== "" && (Number(params.value.slice(0, -1)) <=  60
                                && Number(params.value.slice(0, -1)) >= 0),
        'Amber-Cell': (params) => Number(params.value.slice(0, -1)) > 60 
                                && Number(params.value.slice(0, -1)) <= 75,
        'Red-Cell': (params) => Number(params.value.slice(0, -1)) > 75
    };

    const similarityScoreComparator = (valueA: string, valueB: string) => {
        const numA = Number(valueA.slice(0, -1));
        const numB = Number(valueB.slice(0, -1));
        return numA - numB;
    };

    const addSimilarityScoreCellClassRules = (colDef: any) => {
        return {
            ...colDef,
            cellClassRules: similarityScoreCellClassRules,
            comparator: similarityScoreComparator
        }
    };


    switch (category) {
        case 'jobroles':
            return [{
                headerName: 'Job Role Table',
                headerClass: 'custom-header-title',
                children: [
                    createColumn('Job Title', 'Job_Title', 300),
                    addSimilarityScoreCellClassRules(
                        createColumn('Similarity Score', 'Similarity_Score')
                    ),
                    createColumn('Job Description', 'Job_Description'),
                    createColumn('Sectors', 'Sectors'),
                    createColumn('Subsectors', 'Sub_Sectors'),
                    createColumn('Job Type', 'Job_Type'),
                    createColumn('Job Family', 'Job_Family'),
                    createColumn('Related Functional Areas', 'Functional_Areas'),
                    createColumn('Demand Status', 'Demand_Status'),
                    createColumn('Keywords', 'Keywords'),
                    createColumn('Skills and Competencies', 'Skills_And_Competencies'),
                    createColumn('Reskilling Upskilling', 'Reskilling_Upskilling'),
                    createColumn('Related Technologies and Tools', 'Related_Technologies_And_Tools'),
                    createColumn('Potential Transition Roles', 'Potential_Transition_Roles'),
                    createColumn('Potential Transition Roles Link', 'Potential_Transition_Roles_LINK'),
                ]
            }];
        case 'sectors':
            return [{
                headerName: 'Sector Table',
                headerClass: 'custom-header-title',
                children: [
                    createColumn('Sector Name', 'Name'),
                    addSimilarityScoreCellClassRules(
                        createColumn('Similarity Score', 'Similarity_Score')
                    ),
                    createColumn('Sector Description', 'Description'),
                    createColumn('Related Job Roles', 'Related_Job_Roles'),
                    createColumn('Related Subsectors', 'Related_Sub_Sectors'),
                ]
            }];
        case 'subsectors':
            return [{
                headerName: 'Subsector Table',
                headerClass: 'custom-header-title',
                children: [
                    createColumn('Subsector Name', 'Name'),
                    addSimilarityScoreCellClassRules(
                        createColumn('Similarity Score', 'Similarity_Score')
                    ),
                    createColumn('Subsector Description', 'Description'),
                    createColumn('Related Job Roles', 'Related_Job_Roles'),
                    createColumn('Related Sectors', 'Related_Sectors'),
                ]
            }];
        case 'jobfamilies':
            return [{
                headerName: 'Job Family Table',
                headerClass: 'custom-header-title',
                children: [
                    createColumn('Job Family Name', 'Name'),
                    addSimilarityScoreCellClassRules(
                        createColumn('Similarity Score', 'Similarity_Score')
                    ),
                    createColumn('Job Family Description', 'Description'),
                    createColumn('Related Functional Areas', 'Related_Functional_Areas'),
                    createColumn('Related Job Roles', 'Related_Job_Roles'),
                ]
            }];
        case 'functionalareas':
            return [{
                headerName: 'Functional Area Table',
                headerClass: 'custom-header-title',
                children: [
                    createColumn('Functional Area Name', 'Name'),
                    addSimilarityScoreCellClassRules(
                        createColumn('Similarity Score', 'Similarity_Score')
                    ),
                    createColumn('Functional Area Description', 'Description'),
                    createColumn('Related Job Families', 'Related_Job_Families'),
                    createColumn('Related Job Roles', 'Related_Job_Roles'),
                ]
            }];
        case 'pendings':
            return [{
                headerName: 'Pending Job Roles',
                headerClass: 'custom-header-title',
                children: [
                    createColumn('Pending Job Title', 'Job_Title', 300),
                    addSimilarityScoreCellClassRules(
                        createColumn('Similarity Score', 'Similarity_Score')
                    ),
                    createColumn('Job Description', 'Job_Description'),
                    createColumn('Sectors', 'Sectors'),
                    createColumn('Subsectors', 'Sub_Sectors'),
                    createColumn('Job Type', 'Job_Type'),
                    createColumn('Job Family', 'Job_Family'),
                    createColumn('Related Functional Areas', 'Related_Functional_Areas'),
                    createColumn('Demand Status', 'Demand_Status'),
                    createColumn('Keywords', 'Keywords'),
                    createColumn('Skills and Competencies', 'Skills_And_Competencies'),
                    createColumn('Reskilling Upskilling', 'Reskilling_Upskilling'),
                    createColumn('Related Technologies and Tools', 'Related_Technologies_And_Tools'),
                    createColumn('Potential Transition Roles', 'Potential_Transition_Roles'),
                    createColumn('Potential Transition Roles Link', 'Potential_Transition_Roles_LINK'),
                ]
            }];
        case 'jobdemands':
            return [{
                headerName: 'Job Demand Table',
                headerClass: 'custom-header-title',
                children: [
                    createColumn('Job Demand', 'Name')
                ]
            }];
        case 'jobtypes':
            return [{
                headerName: 'Job Type Table',
                headerClass: 'custom-header-title',
                children: [
                    createColumn('Job Type', 'Name')
                ]
            }];
        case 'skills':
            return [{
                headerName: 'Skills Table',
                headerClass: 'custom-header-title',
                children: [
                    createColumn('Skill Name', 'Name'),
                    createColumn('Skill Description', 'Description'),
                ]
            }];
        default:
            console.error('Unknown category selected');
            return [];
    }
}

export default columnModel;
