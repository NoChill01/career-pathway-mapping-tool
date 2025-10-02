import React, { useEffect, useState, useCallback } from "react";
import Select from "react-select";
import { fetchData, updateFormData, setOptionsFromCategory } from "../../utils/formUtils";
import { handleDataPost, handleDataPut, handleDataDelete } from "../../routes";
import AddNewButton from "../AddNewButton";
import DualForm from "../DualForm";
import SimilarityHeader from "../SimilarityHeader";

interface FormProps {
    editable: boolean;
    id: string | undefined;
    setEditable: (editable: boolean) => void;
    formType: string;
    handleFunctionStates: any;
    onSuccess?: (data: any) => void;
    setRequired: (required: boolean) => void;
    inDualForm?: boolean;
}


const JobForm: React.FC<FormProps> = ({ editable, id, setEditable, formType, handleFunctionStates, onSuccess, setRequired, inDualForm }) => {

    // Options for Select Components
    const [options, setOptions] = useState<{ [key: string]: { value: string; label: string; }[] }>({
        sectors: [],
        subsectors: [],
        functionalareas: [],
        jobfamilies: [],
        skills: [],
        jobtypes: [],
        jobdemands: [],
        jobroles: []
    });

    // Initial Form Data for View/Edit
    const [initialData, setInitialData] = useState<any>(null);

    // Form Data
    const [formData, setFormData] = useState<any>({
        JOB_TITLE: "",
        SECTORS: [],
        SUBSECTORS: [],
        FUNCTIONAL_AREAS: [],
        FAMILIES: [],
        JOB_KEYWORDS: "",
        JOB_TYPE: "",
        JOB_DEMAND: "",
        JOB_DESC: "",
        SKILLS: [],
        RELATED_TECH_TOOLS: "",
        POTENTIAL_TRANSITION_JOBS: [],
        POTENTIAL_TRANSITION_ROLES: "",
        REQUIRED_RESKILL_UPSKILL: "",
        SIMILARITY_SCORE: 0,
        MOST_SIMILAR_JOB: 0,
        MOST_SIMILAR_JOB_TITLE: "",
        APPROVAL_STATUS: 0
    });

    useEffect(() => {
        const updateFormDataWrapper = (jobroleData: any) => {
            updateFormData(jobroleData, 'jobroles', setFormData, setInitialData);
        };
        const fetchDataHelper = async () => {
            await fetchData(
                ['sectors', 'subsectors', 'functionalareas', 'jobfamilies', 'skills', 'jobtypes', 'jobdemands', 'jobroles'],
                setOptions, 'jobroles', formType, id, updateFormDataWrapper);
        }

        fetchDataHelper();

    }, [formType, id]);

    // handler for successful sector addition
    const handleSectorSuccess = async (newSector: any) => {
        setOptions((prevOptions) => ({
            ...prevOptions,
            subsectors: [...prevOptions.subsectors, {
                value: newSector.SECTOR_NAME,
                label: newSector.SECTOR_NAME
            }]
        }));
    };

    // handler for successful subsector addition
    const handleSubsectorSuccess = (newSubsector: any) => {
        setOptions((prevOptions) => ({
            ...prevOptions,
            subsectors: [...prevOptions.subsectors, {
                value: newSubsector.SUBSECTOR_NAME,
                label: newSubsector.SUBSECTOR_NAME
            }]
        }));
    };

    // handler for successful job family addition
    const handleJobFamilySuccess = (newJobFamily: any) => {
        setOptions((prevOptions) => ({
            ...prevOptions,
            jobfamilies: [...prevOptions.jobfamilies, {
                value: newJobFamily.JOB_FAM_NAME,
                label: newJobFamily.JOB_FAM_NAME
            }]
        }));
    };
 // handler for successful job role addition
    const handleFunctionalAreaSuccess = (newFunctionalArea: any) => {
        setOptions((prevOptions) => ({
            ...prevOptions,
            functionalareas: [...prevOptions.functionalareas, {
                value: newFunctionalArea.JOB_FUNC_AREA_NAME,
                label: newFunctionalArea.JOB_FUNC_AREA_NAME
            }]
        }));
    };

    // handler for successful job role addition
    const handleSubmit = useCallback(async () => {
        if (formData.JOB_TITLE === ""
            || formData.JOB_TYPE === ""
            || formData.JOB_DEMAND === "") {
            setRequired(false);
            return;
        }
        try {
            const newJobRole = await handleDataPost('jobroles', formData);
            if (onSuccess) {
                onSuccess(newJobRole);
            }
        } catch (error) {
            console.error('Submission error', error);
        }
    }, [formData, onSuccess, setRequired]);

    // handler for editing form
    const handleEdit = useCallback(() => {
        setEditable(true);
    }, [setEditable]);

    // handler for saving form
    const handleSave = useCallback(async () => {
        handleDataPut('jobroles', formData, initialData, id);
        setEditable(false);
    }, [formData, initialData, id, setEditable]);

    // handler for deleting form
    const handleDelete = useCallback(async () => {
        handleDataDelete("jobroles", id);
    }, [id]);

    // handler for approving form
    const handleApprove = useCallback(async () => {
        const approvalData = { ...formData, APPROVAL_STATUS: 1 };
        handleDataPut('jobroles', approvalData, initialData, id);
    }, [formData, initialData, id]);

    // handle form submission type
    useEffect(() => {
        if (handleFunctionStates.ishandleSubmit) {
          handleSubmit();
          handleFunctionStates.setIshandleSubmit(false);
        }
        if (handleFunctionStates.ishandleEdit) {
          handleEdit();
        }
        if (handleFunctionStates.ishandleSave) {
          handleSave();
        }
        if (handleFunctionStates.ishandleDelete) {
          handleDelete();
        }
        if (handleFunctionStates.ishandleApprove) {
          handleApprove();
        }
    
      }, [handleDelete, handleEdit, handleSave, handleSubmit, handleApprove, handleFunctionStates]);

    const [dualFormShow, setDualFormShow] = useState(false);

    return (
        <div className="text-textGray">
            <SimilarityHeader
                similarity_score={formData.SIMILARITY_SCORE}
                title={formData.MOST_SIMILAR_JOB_TITLE}
                setDualFormShow={setDualFormShow}
                formType={formType}
            />
            {dualFormShow && id && ( 
                <DualForm 
                    category="jobroles" 
                    show={true} 
                    onClose={() => setDualFormShow(false)} 
                    Id1={id} 
                    Title1={formData.JOB_TITLE} 
                    Id2={formData.MOST_SIMILAR_JOB}
                    Title2={formData.MOST_SIMILAR_JOB_TITLE} 
                />
            )}
            <form className={`flex ${inDualForm ? "flex-col" : "flex-col sm:flex-row"} gap-4`} data-testid="jobroles-form">
                <div className="flex flex-1 flex-col gap-7 sm:gap-5">
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between">
                            <label className="font-medium" htmlFor="jobtitle">Job Title:</label>
                            {formType === 'add' && (<p className="text-xs text-red-500">*Required</p>)}
                        </div>
                        <input
                            id="jobtitle"
                            className="border rounded px-3 py-2 mt-1"
                            type="text"
                            value={formData.JOB_TITLE}
                            placeholder=""
                            required
                            disabled={!editable}
                            onChange={(e) => setFormData({ ...formData, JOB_TITLE: e.target.value })} />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between mb-2">
                            <label className="font-medium" htmlFor="sectors">Sectors:</label>
                            {editable && (<AddNewButton category="sectors" onSuccess={handleSectorSuccess} />)}
                        </div>
                        <Select
                            inputId="sectors"
                            isMulti
                            name="sectors"
                            options={options.sectors}
                            className="basic-multi-select"
                            classNamePrefix="select"
                            isSearchable
                            placeholder="Select sectors..."
                            value={options.sectors.filter(option => formData.SECTORS.includes(option.value))}
                            isDisabled={!editable}
                            onChange={(selectedOptions) => setFormData({ ...formData, SECTORS: selectedOptions ? selectedOptions.map(option => option.value) : [] })}
                            onMenuOpen={() => setOptionsFromCategory('sectors', setOptions)}
                        />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between mb-2">
                            <label className="font-medium" htmlFor="subsectors">Subsectors:</label>
                            {editable && (<AddNewButton category="subsectors" onSuccess={handleSubsectorSuccess} />)}
                        </div>
                        <Select
                            inputId="subsectors"
                            isMulti
                            name="subsectors"
                            options={options.subsectors}
                            className="basic-multi-select"
                            classNamePrefix="select"
                            isSearchable
                            placeholder="Select subsectors..."
                            value={options.subsectors.filter(option => formData.SUBSECTORS.includes(option.value))}
                            isDisabled={!editable}
                            onChange={(selectedOptions) => setFormData({ ...formData, SUBSECTORS: selectedOptions ? selectedOptions.map(option => option.value) : [] })}
                            onMenuOpen={() => setOptionsFromCategory('subsectors', setOptions)}
                        />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between mb-2">
                            <label className="font-medium" htmlFor="functionalareas">Functional Areas:</label>
                            {editable && (<AddNewButton category="functionalareas" onSuccess={handleFunctionalAreaSuccess} />)}
                        </div>
                        <Select
                            inputId="functionalareas"
                            isMulti
                            name="functionalareas"
                            options={options.functionalareas}
                            className="basic-multi-select"
                            classNamePrefix="select"
                            isSearchable
                            placeholder="Select functional areas..."
                            value={options.functionalareas.filter(option => formData.FUNCTIONAL_AREAS.includes(option.value))}
                            isDisabled={!editable}
                            onChange={(selectedOptions) => setFormData({ ...formData, FUNCTIONAL_AREAS: selectedOptions ? selectedOptions.map(option => option.value) : [] })}
                            onMenuOpen={() => setOptionsFromCategory('functionalareas', setOptions)}
                        />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between mb-2">
                            <label className="font-medium" htmlFor="jobfamilies">Job Families:</label>
                            {editable && (<AddNewButton category="jobfamilies" onSuccess={handleJobFamilySuccess} />)}
                        </div>
                        <Select
                            inputId="jobfamilies"
                            isMulti
                            name="jobfamilies"
                            options={options.jobfamilies}
                            className="basic-multi-select"
                            classNamePrefix="select"
                            isSearchable
                            placeholder="Select job families..."
                            value={options.jobfamilies.filter(option => formData.FAMILIES.includes(option.value))}
                            isDisabled={!editable}
                            onChange={(selectedOptions) => setFormData({ ...formData, FAMILIES: selectedOptions ? selectedOptions.map(option => option.value) : [] })}
                            onMenuOpen={() => setOptionsFromCategory('jobfamilies', setOptions)}
                        />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <label className="font-medium" htmlFor="keywords">Keywords:</label>
                        <input
                            id="keywords"
                            className="border rounded px-3 py-2 mt-1"
                            type="text"
                            value={formData.JOB_KEYWORDS}
                            disabled={!editable}
                            onChange={(e) => setFormData({ ...formData, JOB_KEYWORDS: e.target.value })} />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between">
                            <label className="font-medium" htmlFor="jobtypes">Job Type:</label>
                            {formType === 'add' && (<p className="text-xs text-red-500">*Required</p>)}
                        </div>
                        <Select
                            inputId="jobtypes"
                            name="jobtypes"
                            options={options.jobtypes}
                            className="basic-multi-select"
                            classNamePrefix="select"
                            isSearchable
                            placeholder="Select job type..."
                            value={options.jobtypes.filter(option => formData.JOB_TYPE.includes(option.value))}
                            isDisabled={!editable}
                            onChange={(selectedOption) => setFormData({ ...formData, JOB_TYPE: selectedOption ? selectedOption.value : '' })}
                            onMenuOpen={() => setOptionsFromCategory('jobtypes', setOptions)}
                        />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between">
                            <label className="font-medium" htmlFor="demands">Demand Status:</label>
                            {formType === 'add' && (<p className="text-xs text-red-500">*Required</p>)}
                        </div>

                        <Select
                            inputId="demands"
                            name="demand"
                            options={options.jobdemands}
                            className="basic-multi-select"
                            classNamePrefix="select"
                            isSearchable
                            placeholder="Select demand..."
                            value={options.jobdemands.filter(option => formData.JOB_DEMAND.includes(option.value))}
                            isDisabled={!editable}
                            onChange={(selectedOption) => setFormData({ ...formData, JOB_DEMAND: selectedOption ? selectedOption.value : '' })}
                            onMenuOpen={() => setOptionsFromCategory('jobdemands', setOptions)}
                        />
                    </div>
                </div>
                <div className="flex flex-1 flex-col gap-7 sm:gap-4">
                    <div className="flex flex-1 flex-col">
                        <label className="font-medium" htmlFor="job-desc-input">Job Description:</label>
                        <textarea
                            id="job-desc-input"
                            className="border rounded px-3 py-2 mt-1 text-wrap"
                            rows={3}
                            value={formData.JOB_DESC}
                            disabled={!editable}
                            onChange={(e) => setFormData({ ...formData, JOB_DESC: e.target.value })} />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <label className="font-medium" htmlFor="skills">Skills:</label>
                        <Select
                            inputId="skills"
                            isMulti
                            name="skills"
                            options={options.skills}
                            className="basic-multi-select"
                            classNamePrefix="select"
                            isSearchable
                            placeholder="Select skills..."
                            value={options.skills.filter(option => formData.SKILLS.includes(option.value))}
                            isDisabled={!editable}
                            onChange={(selectedOptions) => setFormData({ ...formData, SKILLS: selectedOptions ? selectedOptions.map(option => option.value) : [] })}
                            onMenuOpen={() => setOptionsFromCategory('skills', setOptions)}
                        />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <label className="font-medium" htmlFor="tech-tools-input">Related Tech Tools:</label>
                        <textarea
                            id="tech-tools-input"
                            className="border rounded px-3 py-2 mt-1"
                            rows={2}
                            value={formData.RELATED_TECH_TOOLS}
                            disabled={!editable}
                            onChange={(e) => setFormData({ ...formData, RELATED_TECH_TOOLS: e.target.value })} />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <label className="font-medium" htmlFor="job-roles-select">Potential Transition Roles(select):</label>
                        <Select
                            inputId="job-roles-select"
                            isMulti
                            name="transitionRoles"
                            options={options.jobroles}
                            className="basic-multi-select"
                            classNamePrefix="select"
                            isSearchable
                            placeholder="Select potential transition roles..."
                            value={options.jobroles.filter(option => formData.POTENTIAL_TRANSITION_JOBS.includes(option.value))}
                            isDisabled={!editable}
                            onChange={(selectedOptions) => setFormData({ ...formData, POTENTIAL_TRANSITION_JOBS: selectedOptions ? selectedOptions.map(option => option.value) : [] })}
                            onMenuOpen={() => setOptionsFromCategory('jobroles', setOptions)}
                        />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <label className="font-medium" htmlFor="job-roles-input">Potential Transition Roles(text):</label>
                        <input
                            id="job-roles-input"
                            className="border rounded px-3 py-2 mt-1"
                            type="text"
                            value={formData.POTENTIAL_TRANSITION_ROLES}
                            disabled={!editable}
                            onChange={(e) => setFormData({ ...formData, POTENTIAL_TRANSITION_ROLES: e.target.value })} />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <label className="font-medium" htmlFor="upskilling">Required Upskilling:</label>
                        <textarea
                            id="upskilling"
                            className="border rounded px-3 py-2 mt-1"
                            rows={2}
                            value={formData.REQUIRED_RESKILL_UPSKILL}
                            disabled={!editable}
                            onChange={(e) => setFormData({ ...formData, REQUIRED_RESKILL_UPSKILL: e.target.value })} />
                    </div>
                </div>
            </form>
        </div>
    );
};

export default JobForm;