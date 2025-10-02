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


const JobDemandForm: React.FC<FormProps> = ({ editable, id, setEditable, formType, handleFunctionStates, onSuccess, setRequired }) => {
    const [initialData, setInitialData] = useState<any>(null);
    const [formData, setFormData] = useState<any>({
        CURRENT_DEMAND_DESC: ""
    });

    const [isDeleting, setIsDeleting] = useState(false);
    // Handle form submission
    const handleSubmit = useCallback(async () => {
        if (formData.CURRENT_DEMAND_DESC === "") {
            setRequired(false);
            return new Error("Job Demand Description is required.");
        }
        try {
            const newJobDemand = await handleDataPost('jobdemands', formData);
            if (onSuccess) {
                onSuccess(newJobDemand);
            }
        } catch (error) {
            console.error('Error submitting job demand:', error);
        }
    }, [formData, onSuccess, setRequired]);

    // Handle form edit
    const handleEdit = useCallback(() => {
        setEditable(true);
    }, [setEditable]);

    // Handle form save
    const handleSave = useCallback(async () => {
        await handleDataPut('jobdemands', formData, initialData, id);
        setEditable(false);
    }, [formData, initialData, id, setEditable]);

    // Handle delete from form
    const handleDelete = useCallback(async () => {
        if (isDeleting) return; // Prevent multiple calls
        setIsDeleting(true); // Set the flag to true

        try {
            await handleDataDelete("jobdemands", id);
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
        const updateFormDataWrapper = (jobdemandData: any) => {
            updateFormData(jobdemandData, 'jobdemands', setFormData, setInitialData);
        };

        fetchData(['jobdemands'], null, 'jobdemands', formType, id, updateFormDataWrapper);
    }, [formType, id]);

    return (
        <div className='text-textGray'>
            <form className="flex flex-row gap-4" data-testid="jobdemands-form">
                <div className="flex flex-1 flex-col">
                    <div className="flex flex-1 flex-col">
                        <div className="flex items-center justify-between">
                            <label className="font-medium" htmlFor="jobdemand-desc-input">Job Demand Description:</label>
                            {formType === 'add' && (<p className="text-xs text-red-500">*Required</p>)}
                        </div>
                        <input 
                            id="jobdemand-desc-input"
                            disabled={!editable}
                            className="border rounded px-3 py-2 mt-1 text-FormText"
                            type="text" 
                            placeholder="" 
                            value={formData.CURRENT_DEMAND_DESC} 
                            onChange={(e) => setFormData({...formData, CURRENT_DEMAND_DESC: e.target.value})}
                        />
                    </div>
                </div>
            </form>
        </div>
    );
}

export default JobDemandForm;