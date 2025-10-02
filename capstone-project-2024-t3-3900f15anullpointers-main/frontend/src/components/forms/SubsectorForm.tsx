import React, { useEffect, useState, useCallback } from "react";
import Select from "react-select"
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

const SubsectorForm: React.FC<FormProps> = ({ editable, id, setEditable, formType, handleFunctionStates, onSuccess, setRequired, inDualForm }) => {

    // Options for Select Components
    const [options, setOptions] = useState<{ [key: string]: { value: string; label: string; }[] }>({
        sectors: [],
        jobroles: []
    });

    // Initial Form Data for View/Edit
    const [initialData, setInitialData] = useState<any>(null);

    // Form Data
    const [formData, setFormData] = useState<any>({
        SUBSECTOR_NAME: "",
        SUBSECTOR_DESC: "",
        SECTOR: [],
        JOB_ROLES: [],
        SIMILARITY_SCORE: 0,
        MOST_SIMILAR_SUBSECTOR: 0,
        MOST_SIMILAR_SUBSECTOR_NAME: ""
    });

    const [dualFormShow, setDualFormShow] = useState(false);

    useEffect(() => {
        const updateFormDataWrapper = (subsectorsData: any) => {
            updateFormData(subsectorsData, 'subsectors', setFormData, setInitialData);
        };

        fetchData(['sectors', 'jobroles'], setOptions, 'subsectors', formType, id, updateFormDataWrapper);
    }, [formType, id]);

    // Add new sector to the form
    const handleSectorSuccess = (newSector: any) => {
        setOptions((prevOptions) => ({
            ...prevOptions,
            subsectors: [...prevOptions.subsectors, {
                value: newSector.SECTOR_NAME,
                label: newSector.SECTOR_NAME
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
        if (formData.SUBSECTOR_NAME === "") {
            setRequired(false);
            return;
        }
        try {
            const newSubsector = await handleDataPost('subsectors', formData);
            if (onSuccess) {
                onSuccess(newSubsector);
            }
        } catch (error) {
            console.error('Error submitting Subsector:', error);
        }
    }, [formData, onSuccess, setRequired]);

    // Handle form edit
    const handleEdit = useCallback(async () => {
        setEditable(true);
    }, [setEditable]);

    // Handle form save
    const handleSave = useCallback(async () => {
        handleDataPut('subsectors', formData, initialData, id);
        setEditable(false);
    }, [formData, initialData, id, setEditable]);

    // Handle delete from form
    const handleDelete = useCallback(async () => {
        handleDataDelete('subsectors', id);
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
                title={formData.MOST_SIMILAR_SUBSECTOR_NAME}
                setDualFormShow={setDualFormShow}
                formType={formType}
            />
            {dualFormShow && id && ( 
                <DualForm
                    category="subsectors"
                    show={true}
                    onClose={() => setDualFormShow(false)}
                    Id1={id}
                    Title1={formData.SUBSECTOR_NAME}
                    Id2={formData.MOST_SIMILAR_SUBSECTOR}
                    Title2={formData.MOST_SIMILAR_SUBSECTOR_NAME}
                />
            )}
            <form className="flex flex-col sm:flex-row gap-4" data-testid="subsector-form">
                <div className="flex flex-1 flex-col gap-7 sm:gap-5">
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between">
                            <label className="font-medium" htmlFor="subsector-name-input">Subsector Name:</label>
                            {formType === 'add' && (<p className="text-xs text-red-500">*Required</p>)}
                        </div>
                        <input className="border rounded px-3 py-2 mt-1"
                            id="subsector-name-input"
                            type="text"
                            placeholder=""
                            value={formData.SUBSECTOR_NAME}
                            disabled={!editable}
                            onChange={(e) => setFormData({ ...formData, SUBSECTOR_NAME: e.target.value })} />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <label className="font-medium" htmlFor="subsector-desc-input">Subsector Description:</label>
                        <textarea className="border rounded px-3 py-2 mt-1"
                            id="subsector-desc-input"
                            rows={4}
                            value={formData.SUBSECTOR_DESC}
                            disabled={!editable}
                            onChange={(e) => setFormData({ ...formData, SUBSECTOR_DESC: e.target.value })} />
                    </div>
                </div>
                <div className="flex flex-1 flex-col gap-5">
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between mb-2">
                            <label className="font-medium" htmlFor="sectors">Sectors:</label>
                            {editable && (<AddNewButton category="sectors" onSuccess={handleSectorSuccess} />)}
                        </div>
                        <Select
                            // isMulti
                            inputId="sectors"
                            name="sectors"
                            options={options.sectors}
                            className="basic-multi-select"
                            classNamePrefix="select"
                            isSearchable
                            placeholder="Select sectors..."
                            value={options.sectors.filter(option => formData.SECTOR.includes(option.value))}
                            isDisabled={!editable}
                            onChange={(selectedOption) => setFormData({ ...formData, SECTOR: selectedOption ? [selectedOption.value] : [] })}
                            onMenuOpen={() => setOptionsFromCategory('sectors', setOptions)}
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

export default SubsectorForm;