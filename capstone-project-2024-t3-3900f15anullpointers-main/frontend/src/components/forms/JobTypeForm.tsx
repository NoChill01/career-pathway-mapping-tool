import React, { useState, useEffect, useCallback } from 'react';
import { fetchData, updateFormData } from "../../utils/formUtils";
import { handleDataDelete, handleDataPost, handleDataPut } from "../../routes";
import { toast } from "react-toastify";

interface FormProps {
    editable: boolean;
    id: string | undefined;
    setEditable: (editable: boolean) => void;
    formType: string;
    handleFunctionStates: any;
    onSuccess?: (data: any) => void;
    setRequired: (required: boolean) => void;
}

const JobTypeForm: React.FC<FormProps> = ({ editable, id, setEditable, formType, handleFunctionStates, onSuccess, setRequired }) => {
    const [initialData, setInitialData] = useState<any>(null);
    const [formData, setFormData] = useState<any>({
        JOB_TYPE_DESC: ""
    });

    const [isDeleting, setIsDeleting] = useState(false);

    // Handle form submission
    const handleSubmit = useCallback(async () => {
        if (formData.JOB_TYPE_DESC === "") {
            setRequired(false);
            return new Error("Job Type Description is required.");
        }
        try {
            const newJobType = await handleDataPost('jobtypes', formData);
            if (onSuccess) {
                onSuccess(newJobType);
            }
        } catch (error) {
            console.error('Error submitting job type:', error);
        }
    }, [formData, onSuccess, setRequired]);

    // Handle form edit
    const handleEdit = useCallback(() => {
        setEditable(true);
    }, [setEditable]);

    // Handle form save
    const handleSave = useCallback(async () => {
        handleDataPut('jobtypes', formData, initialData, id);
        setEditable(false);
    }, [formData, initialData, id, setEditable]);

    // Handle delete from form
    const handleDelete = useCallback(async () => {
        if (isDeleting) return; // Prevent multiple calls
        setIsDeleting(true); // Set the flag to true

        try {
            await handleDataDelete("jobtypes", id);
        } catch (error: any) {
            if (error.response && error.response.data && error.response.data.detail) {
                toast.error(error.response.data.detail);
            } else {
                toast.error("An error occurred while deleting the job type.");
            }
            // Reset the delete state in parent component
            handleFunctionStates.setIshandleDelete(false);

            // Reset any other relevant states in parent component
            if (handleFunctionStates.setConfirmDelete) {
                handleFunctionStates.setConfirmDelete(false);
            }
        } finally {
            setIsDeleting(false); // Reset the flag
        }
    }, [isDeleting, id, handleFunctionStates]);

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

    useEffect(() => {
        const updateFormDataWrapper = (jobtypeData: any) => {
            updateFormData(jobtypeData, 'jobtypes', setFormData, setInitialData);
        };

        fetchData(['jobtypes'], null, 'jobtypes', formType, id, updateFormDataWrapper);
    }, [formType, id]);

    return (
        <div className='text-textGray'>
            <form className="flex flex-col sm:flex-row gap-4" data-testid="jobtypes-form">
                <div className="flex flex-1 flex-col gap-7 sm:gap-5">
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between">
                            <label className="font-medium" htmlFor="jobtypes">Job Type Description:</label>
                            {formType === 'add' && (<p className="text-xs text-red-500">*Required</p>)}
                        </div>
                        <input 
                            id="jobtypes" 
                            className="border rounded px-3 py-2 mt-1" 
                            placeholder="" 
                            type="text" 
                            value={formData.JOB_TYPE_DESC}
                            disabled={!editable}
                            onChange={(e) => setFormData({...formData, JOB_TYPE_DESC: e.target.value})}
                        />
                    </div>
                </div>
            </form>
        </div>
    );
}

export default JobTypeForm;