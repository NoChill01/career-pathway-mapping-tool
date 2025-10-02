import React from "react";
import { handleCategoryParams } from "../routes/";

// CategoryButton component that displays a button with the given text and category
interface CategoryButtonProps {
    text: string;
    category: string;
}


const CategoryButton: React.FC<CategoryButtonProps> = ({ text, category }) => {
    return (
        <button 
            className="bg-buttonGreen hover:bg-buttonGreenHover active:bg-buttonGreenActive transform transition-transform duration-300 hover:scale-105 rounded-md p-6 w-full text-xl" 
            onClick={() => handleCategoryParams(category)}>{text}
        </button>
    );
};

export default CategoryButton;