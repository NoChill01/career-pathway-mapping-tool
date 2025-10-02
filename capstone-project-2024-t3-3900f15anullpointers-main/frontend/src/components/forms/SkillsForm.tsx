import React, { useEffect, useState, useCallback } from "react";
import { fetchData, updateFormData } from "../../utils/formUtils";
import { handleDataPost, handleDataPut, handleDataDelete } from "../../routes";

interface FormProps {
    editable: boolean;
    id: string | undefined;
    setEditable: (editable: boolean) => void;
    formType: string;
    handleFunctionStates: any;
    onSuccess?: (data: any) => void;
    setRequired: (required: boolean) => void;
}

const SkillsForm: React.FC<FormProps> = ({ editable, id, setEditable, formType, handleFunctionStates, onSuccess, setRequired }) => {
    // Initial Form Data for View/Edit
    const [initialData, setInitialData] = useState<any>(null);

    // Form Data
    const [formData, setFormData] = useState<any>({
        SKILL_NAME: "",
        SKILL_DESC: ""
    });

    // Handle form submission
    const handleSubmit = useCallback(async () => {
        if (formData.SKILL_NAME === "") {
            setRequired(false);
            return;
        }
        try {
            const newSkill = await handleDataPost('skills', formData);
            if (onSuccess) {
                onSuccess(newSkill);
            }
        } catch (error) {
            console.error('Error submitting skill:', error);
        }
    }, [formData, onSuccess, setRequired]);

    // Handle form edit
    const handleEdit = useCallback(() => {
        setEditable(true);
    }, [setEditable]);

    // Handle form save
    const handleSave = useCallback(async () => {
        handleDataPut('skills', formData, initialData, id);
        setEditable(false);
    }, [formData, initialData, id, setEditable]);

    // Handle delete from form
    const handleDelete = useCallback(async () => {
        handleDataDelete("skills", id);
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

    useEffect(() => {
        const updateFormDataWrapper = (skillsData: any) => {
            updateFormData(skillsData, 'skills', setFormData, setInitialData);
        };

        fetchData([], null, 'skills', formType, id, updateFormDataWrapper);
    }, [formType, id]);

    return (
        <div className="text-textGray">
            <form className="flex flex-row gap-4">
                <div className="flex flex-1 flex-col gap-5">
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between">
                            <label className="font-medium">Skill Name:</label>
                            {formType === 'add' && (<p className="text-xs text-red-500">*Required</p>)}
                        </div>
                        <input
                            className="border rounded px-3 py-2 mt-1"
                            type="text"
                            placeholder=""
                            value={formData.SKILL_NAME}
                            disabled={!editable}
                            onChange={(e) => setFormData({ ...formData, SKILL_NAME: e.target.value })}
                        />
                    </div>
                    <div className="flex flex-1 flex-col">
                        <label className="font-medium">Skill Description:</label>
                        <input
                            className="border rounded px-3 py-2 mt-1"
                            type="text"
                            value={formData.SKILL_DESC}
                            disabled={!editable}
                            onChange={(e) => setFormData({ ...formData, SKILL_DESC: e.target.value })}
                        />
                    </div>
                </div>
            </form>
        </div>
    );
}

export default SkillsForm;