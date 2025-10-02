import React, { useEffect, useState, useCallback } from "react";
import Select from "react-select"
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

const JobFamilyForm: React.FC<FormProps> = ({ editable, id, setEditable, formType, handleFunctionStates, onSuccess, setRequired, inDualForm }) => {

    // Options for Select Components
    const [options, setOptions] = useState<{ [key: string]: { value: string; label: string; }[] }>({
        functionalareas: [],
        jobroles: []
    });

    // Initial Form Data for View/Edit
    const [initialData, setInitialData] = useState<any>(null);

    // Form Data
    const [formData, setFormData] = useState<any>({
        JOB_FAM_NAME: "",
        JOB_FAM_DESC: "",
        FUNCAREA: [],
        JOB_ROLES: [],
        SIMILARITY_SCORE: 0,
        MOST_SIMILAR_JOB_FAMILY: 0,
        MOST_SIMILAR_JOB_FAMILY_NAME: ""
    });

    const [dualFormShow, setDualFormShow] = useState(false);

    useEffect(() => {
        const updateFormDataWrapper = (jobfamiliesData: any) => {
            updateFormData(jobfamiliesData, 'jobfamilies', setFormData, setInitialData);
        };

        fetchData(['functionalareas', 'jobroles'], setOptions, 'jobfamilies', formType, id, updateFormDataWrapper);
    }, [formType, id]);

    // Add new functional area to the form
    const handleFunctionalAreaSuccess = (newFunctionalArea: any) => {
        setOptions((prevOptions) => ({
            ...prevOptions,
            functionalareas: [...prevOptions.functionalareas, {
                value: newFunctionalArea.JOB_FUNC_AREA_NAME,
                label: newFunctionalArea.JOB_FUNC_AREA_NAME
            }]
        }));
    }

    // Add new job role to the form
    const handleJobRoleSuccess = (newJobRole: any) => {
        setOptions((prevOptions) => ({
            ...prevOptions,
            jobroles: [...prevOptions.jobroles, {
                value: newJobRole.JOB_TITLE,
                label: newJobRole.JOB_TITLE
            }]
        }));
    }

    // Submit form data
    const handleSubmit = useCallback(async () => {
        if (formData.JOB_FAM_NAME === "") {
            setRequired(false);
            return;
        }
        try {
            const newJobFamily = await handleDataPost('jobfamilies', formData);
            if (onSuccess) {
                onSuccess(newJobFamily);
            }
        } catch (error) {
            console.error('Error submitting job family:', error);
        }
    }, [formData, onSuccess, setRequired]);

    // Make form editable
    const handleEdit = useCallback(async () => {
        setEditable(true);
    }, [setEditable]);

    // Save edited data
    const handleSave = useCallback(async () => {
        handleDataPut('jobfamilies', formData, initialData, id);
        setEditable(false);
    }, [formData, initialData, id, setEditable]);

    // Delete data
    const handleDelete = useCallback(async () => {
        handleDataDelete("jobfamilies", id);
    }, [id]);

    // Handle form submission type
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
    
    }, [handleDelete, handleEdit, handleSave, handleSubmit, handleFunctionStates]);

    return (
        <div className="text-textGray">
            <SimilarityHeader
                similarity_score={formData.SIMILARITY_SCORE}
                title={formData.MOST_SIMILAR_JOB_FAMILY_NAME}
                setDualFormShow={setDualFormShow}
                formType={formType}
            />
            {dualFormShow && id && (
                <DualForm
                    category="jobfamilies"  
                    show={true}
                    onClose={() => setDualFormShow(false)}
                    Id1={id}
                    Title1={formData.JOB_FAM_NAME}
                    Id2={formData.MOST_SIMILAR_JOB_FAMILY}
                    Title2={formData.MOST_SIMILAR_JOB_FAMILY_NAME}
                />
            )}
            <form className="flex flex-col sm:flex-row gap-4" data-testid="jobfamilies-form">
                <div className="flex flex-1 flex-col gap-7 sm:gap-5">
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between">
                            <label className="font-medium" htmlFor="jobfam-name-input">Job Family Name:</label>
                            {formType === 'add' && (<p className="text-xs text-red-500">*Required</p>)}
                        </div>
                        <input className="border rounded px-3 py-2 mt-1" type="text"
                            id="jobfam-name-input"
                            value={formData.JOB_FAM_NAME}
                            placeholder=""
                            disabled={!editable}
                            onChange={(e) => setFormData({ ...formData, JOB_FAM_NAME: e.target.value })} />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <label className="font-medium" htmlFor="jobfam-desc-input">Job Family Description:</label>
                        <textarea className="border rounded px-3 py-2 mt-1"
                            id="jobfam-desc-input"
                            value={formData.JOB_FAM_DESC}
                            rows={4}
                            disabled={!editable}
                            onChange={(e) => setFormData({ ...formData, JOB_FAM_DESC: e.target.value })} />
                    </div>
                </div>
                <div className="flex flex-1 flex-col gap-7 sm:gap-5">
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
                            value={options.functionalareas.filter(option => formData.FUNCAREA.includes(option.value))}
                            isDisabled={!editable}
                            onChange={(selectedOptions) => setFormData({ ...formData, FUNCAREA: selectedOptions ? selectedOptions.map(option => option.value) : [] })}
                            onMenuOpen={() => setOptionsFromCategory('functionalareas', setOptions)}
                        />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between mb-2">
                            <label className="font-medium" htmlFor="jobroles">Relevant Job Roles:</label>
                            {editable && (<AddNewButton category="jobroles" onSuccess={handleJobRoleSuccess} />)}
                        </div>
                        <Select
                            inputId="jobroles"
                            isMulti
                            name="jobroles"
                            options={options.jobroles}
                            className="basic-multi-select"
                            classNamePrefix="select"
                            isSearchable
                            placeholder="Select job roles..."
                            value={options.jobroles.filter(option => formData.JOB_ROLES.includes(option.value))}
                            isDisabled={!editable}
                            onChange={(selectedOptions) => setFormData({ ...formData, JOB_ROLES: selectedOptions ? selectedOptions.map(option => option.value) : [] })}
                            onMenuOpen={() => setOptionsFromCategory('jobroles', setOptions)}
                        />
                    </div>
                </div>
            </form>
        </div>
    );
}

export default JobFamilyForm;