import React, { useState } from "react";
import AddForm from "./AddForm";
import { categoryTitleMap } from "../utils/categoryMap";

// Button to add new category within another form
interface AddNewButtonProps {
    category: string;
    onSuccess: (data: any) => void;
}

const AddNewButton: React.FC<AddNewButtonProps> = ({ category, onSuccess }) => {
    const [showForm, setShowForm] = useState(false);

    return (
        <>
            <button
                className="ml-2 text-sm sm:text-lg bg-buttonGreen text-white py-1 px-3 max-w-45 max-h-8 rounded hover:bg-buttonGreenHover border border-borderColor"
                onClick={(e) => {
                    e.preventDefault();
                    setShowForm(true);
                }}
            >
                + Add New {categoryTitleMap[category]}
            </button>
            {showForm && (
                <AddForm
                    show={showForm}
                    onClose={() => setShowForm(false)}
                    selectedCategory={category}
                    formType="add"
                    viewId={undefined}
                    onSuccess={(data) => {
                        onSuccess(data);
                        setShowForm(false);
                    }}
                    isWithinJobForm={true}
                />
            )}
        </>
    );
};

export default AddNewButton;