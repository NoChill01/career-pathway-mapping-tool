import React from "react";
import Modal from "./Modal";
import FormFactory from "./forms/FormFactory";
import { categoryTitleMap } from "../utils/categoryMap";

/// Second form to show details of most similar job
interface DualFormProps {
    show: boolean;
    onClose: () => void;
    Id1: string;
    Title1: string;
    Id2: string;
    Title2: string;
    category: string;
}

const DualForm: React.FC<DualFormProps> = ({ show, onClose, Id1, Id2, Title1, Title2, category}) => {
    const [show1, setShow1] = React.useState(true);
    const handleFunctionStates = {
        ishandleSubmit: false,
        ishandleEdit: false,
        ishandleSave: false,
        ishandleDelete: false,
        ishandleApprove: false,
    };

    const SwitchButton: React.FC<{ onClick: () => void; label: string }> = ({ onClick, label }) => (
        <button
            className="sm:hidden text-xs px-1 py-1 max-h-14 max-w-20 bg-buttonGreen hover:bg-buttonGreenHover active:bg-buttonGreenActive text-white rounded"
            onClick={onClick}
        >
            {label}
        </button>
    );

    return (
        <Modal show={show} onClose={onClose} size="full">
            <div className="flex flex-row gap-4">
                <div className={`flex-1 w-full ${show1 ? '' : 'hidden sm:block'}`}>
                    <div className="flex justify-between pr-4">
                        <div className="flex flex-col sm:flex-row sm:gap-2 sm:items-center">
                            <h2 className="text-xl sm:text-2xl font-bold">Current {categoryTitleMap[category]}:</h2>
                            <p className="text-lg sm:text-xl font-normal ">{Title1}</p>
                        </div>
                        <SwitchButton
                            onClick={() => setShow1(!show1)}
                            label={`Show Similar ${categoryTitleMap[category]}`}
                        />
                    </div>
                    <FormFactory
                        editable={false}
                        id={Id1}
                        setEditable={() => {}}
                        formType="view"
                        handleFunctionStates={handleFunctionStates}
                        setRequired={() => {}}
                        inDualForm={true}
                        category={category}
                    />
                </div>
                <div className={`flex-1 w-full ${show1 ? 'hidden sm:block' : ''}`}>
                    <div className="flex justify-between pr-4">
                        <div className="flex flex-col sm:flex-row sm:gap-2 sm:items-center">
                            <h2 className="text-xl sm:text-2xl font-bold">Most Similar {categoryTitleMap[category]}:</h2>
                            <p className="text-lg sm:text-xl font-normal ">{Title2}</p>
                        </div>
                        <SwitchButton
                            onClick={() => setShow1(!show1)}
                            label={`Show Current ${categoryTitleMap[category]}`}
                        />
                    </div>
                    <FormFactory
                        editable={false}
                        id={Id2}
                        setEditable={() => {}}
                        formType="view"
                        handleFunctionStates={handleFunctionStates}
                        setRequired={() => {}}
                        inDualForm={true}
                        category={category}
                    />
                </div>
            </div>
        </Modal>
    );
};

export default DualForm;