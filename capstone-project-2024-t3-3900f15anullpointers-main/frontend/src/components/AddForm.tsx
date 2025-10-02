import React, { useState } from "react";
import Modal from "./Modal";
import FunctionalAreaForm from "./forms/FunctionalAreaForm";
import JobForm from "./forms/JobForm";
import SubsectorForm from "./forms/SubsectorForm";
import SectorForm from "./forms/SectorForm";
import JobFamilyForm from "./forms/JobFamily";
import JobDemandForm from "./forms/JobDemandForm";
import JobTypeForm from "./forms/JobTypeForm";
import SkillsForm from "./forms/SkillsForm";
import WebScrapeForm from "./forms/WebScrapeForm";
import Cookies from 'js-cookie';
import { toast } from "react-toastify";
import { categoryTitleMap } from "../utils/categoryMap";

// Form that is used to add/edit new categories and to show expanded view
interface AddFormProps {
    onClose: () => void;
    show: boolean;
    selectedCategory: string;
    formType: string;
    viewId?: string;
    onSuccess?: (data: any) => void;
    isWithinJobForm?: boolean;
}

const AddForm: React.FC<AddFormProps> = ({ show, onClose, selectedCategory, formType, viewId, onSuccess, isWithinJobForm = false }) => {
    const adminSessionToken = Cookies.get('adminSessionToken');
    const [editable, setEditable] = React.useState<boolean>(true);
    const [id, setId] = React.useState<string | undefined>(undefined);

    // Close modal and reload page
    const onCloseExtend = () => {
        setIshandleSubmit(false);
        onClose();
        if (selectedCategory === 'webscrape') {
            window.location.reload();
        }
    }
    // Change form type 
    const updateFormType = React.useCallback(async (formType: string, viewId: string | undefined) => {
        switch (formType) {
            case 'add':
                setEditable(true);
                setId(undefined);
                break;
            case 'view':
                setEditable(false);
                setId(viewId);
                break;
            case 'approve':
                setEditable(false);
                setId(viewId);
                break;
            default:
                setEditable(false);
                setId(undefined);
        }
    }, []);

    React.useEffect(() => {
        updateFormType(formType, viewId);
    }, [formType, updateFormType, viewId]);

    // Render form based on selected category
    const renderForm = () => {
        switch (selectedCategory) {
            case 'sectors':
                return <SectorForm editable={editable} id={id} setEditable={setEditable} formType={formType} handleFunctionStates={handleFunctionStates} setRequired={requiredFieldsHelper}
                    onSuccess={(data) => {
                        if (onSuccess) {
                            onSuccess(data);
                        }
                        if (!isWithinJobForm) {
                            // only reload if not within jobForm
                            window.location.reload();
                        }
                        onCloseExtend();
                    }}
                />;
            case 'subsectors':
                return <SubsectorForm editable={editable} id={id} setEditable={setEditable} formType={formType} handleFunctionStates={handleFunctionStates} setRequired={requiredFieldsHelper}
                    onSuccess={(data) => {
                        if (onSuccess) {
                            onSuccess(data);
                        }
                        if (!isWithinJobForm) {
                            // only reload if not within jobForm
                            window.location.reload();
                        }
                        onCloseExtend();
                    }}
                />;
            case 'jobfamilies':
                return <JobFamilyForm editable={editable} id={id} setEditable={setEditable} formType={formType} handleFunctionStates={handleFunctionStates} setRequired={requiredFieldsHelper}
                    onSuccess={(data) => {
                        if (onSuccess) {
                            onSuccess(data);
                        }
                        if (!isWithinJobForm) {
                            // only reload if not within jobForm
                            window.location.reload();
                        }
                        onCloseExtend();
                    }}
                />;
            case 'functionalareas':
                return <FunctionalAreaForm editable={editable} id={id} setEditable={setEditable} formType={formType} handleFunctionStates={handleFunctionStates} setRequired={requiredFieldsHelper}
                    onSuccess={(data) => {
                        if (onSuccess) {
                            onSuccess(data);
                        }
                        if (!isWithinJobForm) {
                            // only reload if not within jobForm
                            window.location.reload();
                        }
                        onCloseExtend();
                    }}
                />;
            case 'jobroles':
                return <JobForm editable={editable} id={id} setEditable={setEditable} formType={formType} handleFunctionStates={handleFunctionStates} setRequired={requiredFieldsHelper}
                    onSuccess={(data) => {
                        if (onSuccess) {
                            onSuccess(data);
                        } else {
                            window.location.reload();
                        }
                        onCloseExtend();
                    }}
                />;
            case 'skills':
                return <SkillsForm editable={editable} id={id} setEditable={setEditable} formType={formType} handleFunctionStates={handleFunctionStates} setRequired={requiredFieldsHelper}
                    onSuccess={(data) => {
                        if (onSuccess) {
                            onSuccess(data);
                        }
                        if (!isWithinJobForm) {
                            window.location.reload();
                        }
                        onCloseExtend();
                    }}
                />;
            case 'jobdemands':
                return <JobDemandForm editable={editable} id={id} setEditable={setEditable} formType={formType} handleFunctionStates={handleFunctionStates} setRequired={requiredFieldsHelper} 
                    onSuccess={(data) => {
                        if (onSuccess) {
                            onSuccess(data);
                        }
                        if (!isWithinJobForm) {
                            window.location.reload();
                        }
                        onClose();
                    }}
                />;
            case 'jobtypes':
                return <JobTypeForm editable={editable} id={id} setEditable={setEditable} formType={formType} handleFunctionStates={handleFunctionStates} setRequired={requiredFieldsHelper} 
                    onSuccess={(data) => {
                        if (onSuccess) {
                            onSuccess(data);
                        }
                        if (!isWithinJobForm) {
                            window.location.reload();
                        }
                        onClose();
                    }}
                />;
            case 'pendings':
                return <JobForm editable={editable} id={id} setEditable={setEditable} formType={formType} handleFunctionStates={handleFunctionStates} setRequired={requiredFieldsHelper}
                onSuccess={(data) => {
                    if (onSuccess) {
                        onSuccess(data);
                    } else {
                        window.location.reload();
                    }
                    onCloseExtend();
                }}
            />;
            case 'webscrape':
                return <WebScrapeForm ishandleSubmit={ishandleSubmit} />;
            default:
                return <JobForm editable={editable} id={id} setEditable={setEditable} formType={formType} handleFunctionStates={handleFunctionStates} setRequired={requiredFieldsHelper}
                    onSuccess={(data) => {
                        if (onSuccess) {
                            onSuccess(data);
                        }
                        onCloseExtend();
                    }}
                />;
        }
    };

    const [ishandleSubmit, setIshandleSubmit] = useState(false);
    const [ishandleEdit, setIshandleEdit] = useState(false);
    const [ishandleSave, setIshandleSave] = useState(false);
    const [ishandleDelete, setIshandleDelete] = useState(false);
    const [ishandleApprove, setIshandleApprove] = useState(false);

    const [showConfirmDelete, setConfirmDelete] = useState(false);

    // When handling the confirm button click:
    const handleConfirmDelete = () => {
        setIshandleDelete(true);
        setConfirmDelete(false); // Close the modal immediately
    };

    const handleFunctionStates = {
        ishandleSubmit,
        ishandleEdit,
        ishandleSave,
        ishandleDelete,
        ishandleApprove,
        setIshandleSubmit,
        setIshandleDelete,
        setConfirmDelete
    }

    const requiredFieldsHelper = (required: boolean) => {
        setIshandleSubmit(required);
        toast.error("Please fill in the all the required fields.");
    }

    // user can only have view access
    if (!adminSessionToken && (formType === 'add' || formType === 'approve')) {return null;}

    return (
        <div className="absolute">
            <Modal onClose={onCloseExtend} show={show}>
                <div className="flex flex-col gap-3 lg:gap-2">
                    {selectedCategory !== 'webscrape' && (
                        <h2 className="text-xl sm:text-2xl font-bold text-textGray">{formType.charAt(0).toUpperCase() + formType.slice(1)} {categoryTitleMap[selectedCategory]}</h2>
                    )}
                    {renderForm()}
                    <div className="flex flex-row-reverse justify-items-end align-items-end">
                        {formType === 'add' && (
                            <button type="button"
                                className="bg-buttonGreen text-white py-2 px-4 rounded hover:bg-buttonGreenHover active:bg-buttonGreenActive transition-colors border border-borderColor"
                                onClick={() => setIshandleSubmit(true)}
                            >
                                Submit
                            </button>
                        )}
                        {((formType === 'view' || formType === 'approve') && !editable && adminSessionToken) && (
                            <button type="button"
                                className="bg-buttonGreen text-white py-2 px-4 rounded hover:bg-buttonGreenHover active:bg-buttonGreenActive transition-colors border border-borderColor"
                                onClick={() => { setIshandleEdit(true); setIshandleSave(false) }}
                            >
                                Edit
                            </button>
                        )}
                        {((formType === 'view' || formType === 'approve') && editable && adminSessionToken) && (
                            <button type="button"
                                className="bg-buttonGreen text-white py-2 px-4 rounded hover:bg-buttonGreenHover active:bg-buttonGreenActive transition-colors border border-borderColor"
                                onClick={() => { setIshandleSave(true); setIshandleEdit(false) }}
                            >
                                Save
                            </button>
                        )}
                        {((formType === 'view' || formType === 'approve') && adminSessionToken) && (
                            <button type="button"
                                className="text-white py-2 px-4 rounded bg-buttonRed hover:bg-buttonRedHover active:bg-buttonRedActive transition-colors mr-2 border border-borderColor"
                                onClick={() => setConfirmDelete(true)}
                            >
                                Delete
                            </button>
                        )}
                        {((formType === 'approve') && adminSessionToken && !editable) && (
                            <button type="button"
                                className="text-white py-2 px-4 rounded bg-buttonGreen hover:bg-buttonGreenHover active:bg-buttonRedActive transition-colors mr-2 border border-borderColor"
                                onClick={() => setIshandleApprove(true)}
                            >
                                Approve
                            </button>
                        )}
                    </div>
                    <Modal show={showConfirmDelete} onClose={() => setConfirmDelete(false)} size="small">
                        <div className="flex flex-col items-center justify-center">
                            <h1 className="text-textGray text-xl font-bold mb-4 text-center">
                                Are you sure you want to delete this entry?
                            </h1>
                            <button
                                type="button"
                                className="bg-buttonGreen text-white py-2 px-4 rounded hover:bg-buttonGreenHover active:bg-buttonGreenActive transition-colors border border-borderColor"
                                onClick={() => handleConfirmDelete()}
                            >
                                Confirm
                            </button>
                        </div>
                    </Modal>
                </div>
            </Modal>
        </div>
    );

}

export default AddForm;