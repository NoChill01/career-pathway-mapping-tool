import React, { useEffect, useState, useCallback } from "react";
import Select from "react-select";
import { fetchData, updateFormData, setOptionsFromCategory } from "../../utils/formUtils";
import { handleDataDelete, handleDataPost, handleDataPut } from "../../routes";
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

const SectorForm: React.FC<FormProps> = ({ editable, id, setEditable, formType, handleFunctionStates, onSuccess, setRequired, inDualForm }) => {

    // Options for Select Components
    const [options, setOptions] = useState<{ [key: string]: { value: string; label: string; }[] }>({
        subsectors: [],
        jobroles: []
    });

    // Initial Form Data for View/Edit
    const [initialData, setInitialData] = useState<any>(null);

    // Form Data
    const [formData, setFormData] = useState<any>({
        SECTOR_NAME: "",
        SECTOR_DESC: "",
        SUBSECTORS: [],
        JOB_ROLES: [],
        SIMILARITY_SCORE: 0,
        MOST_SIMILAR_SECTOR: 0,
        MOST_SIMILAR_SECTOR_NAME: ""
    });

    const [dualFormShow, setDualFormShow] = useState(false);
    
    useEffect(() => {
        const updateFormDataWrapper = (sectorsData: any) => {
            updateFormData(sectorsData, 'sectors', setFormData, setInitialData);
        };

        fetchData(['subsectors', 'jobroles'], setOptions, 'sectors', formType, id, updateFormDataWrapper);
    }, [formType, id]);

    // Add new subsector to the form
    const handleSubsectorSuccess = (newSubsector: any) => {
        setOptions((prevOptions) => ({
            ...prevOptions,
            subsectors: [...prevOptions.subsectors, {
                value: newSubsector.SUBSECTOR_NAME,
                label: newSubsector.SUBSECTOR_NAME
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

    // Handle form submission
    const handleSubmit = useCallback(async () => {
        if (formData.SECTOR_NAME === "") {
            setRequired(false);
            return;
        }
        try {
            const newSector = await handleDataPost('sectors', formData);
            if (onSuccess) {
                onSuccess(newSector);
            }
        } catch (error) {
            console.error('Error submitting sector:', error);
        }
    }, [formData, onSuccess, setRequired]);

    // Handle form edit
    const handleEdit = useCallback(async () => {
        setEditable(true);
    }, [setEditable]);

    // Handle form save
    const handleSave = useCallback(async () => {
        handleDataPut('sectors', formData, initialData, id);
        setEditable(false);
    }, [formData, initialData, id, setEditable]);

    // Handle form delete
    const handleDelete = useCallback(async () => {
        handleDataDelete('sectors', id);
    }, [id]);

    // Form submission type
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
                title={formData.MOST_SIMILAR_SECTOR_NAME}
                setDualFormShow={setDualFormShow}
                formType={formType}
            />
            {dualFormShow && id && (
                <DualForm
                    category="sectors"
                    show={true}
                    onClose={() => setDualFormShow(false)}
                    Id1={id}
                    Title1={formData.SECTOR_NAME}
                    Id2={formData.MOST_SIMILAR_SECTOR}
                    Title2={formData.MOST_SIMILAR_SECTOR_NAME}
                />
            )}
            <form className={`flex ${inDualForm ? "flex-col" : "flex-col sm:flex-row"} gap-4`} data-testid="sector-form">
                <div className="flex flex-1 flex-col gap-7 sm:gap-5">
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between">
                            <label className="font-medium" htmlFor="sector-name-input">Sector Name:</label>
                            {formType === 'add' && (<p className="text-xs text-red-500">*Required</p>)}
                        </div>
                        <input
                            className="border rounded px-3 py-2 mt-1"
                            id="sector-name-input"
                            type="text"
                            value={formData.SECTOR_NAME}
                            disabled={!editable}
                            placeholder=""
                            onChange={(e) => setFormData({ ...formData, SECTOR_NAME: e.target.value })} />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <label className="font-medium" htmlFor="sector-desc-input">Sector Description:</label>
                        <textarea
                            className="border rounded px-3 py-2 mt-1"
                            id="sector-desc-input"
                            rows={3}
                            value={formData.SECTOR_DESC}
                            disabled={!editable}
                            onChange={(e) => setFormData({ ...formData, SECTOR_DESC: e.target.value })} />
                    </div>
                </div>
                <div className="flex flex-1 flex-col gap-7 sm:gap-5">
                    <div className="flex flex-1 flex-col" >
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
                            placeholder="Select job roles.."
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
export default SectorForm;