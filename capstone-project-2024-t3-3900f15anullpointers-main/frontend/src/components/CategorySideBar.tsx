import React, { useState } from 'react';
import '../stylesheets/Tailwind.css';
import CategoryButton from './CategoryButton';
import useClickOutside from '../hooks/useClickOutside';
import Cookies from 'js-cookie';

// Sidebar with each category to switch between pages
interface CategorySideBarProps {
    onClose: () => void;
    exceptions: [React.RefObject<HTMLElement>];
}

const CategorySideBar: React.FC<CategorySideBarProps> = ({ onClose, exceptions }) => {
    const [isOtherExpanded, setIsOtherExpanded] = useState(false); // State to toggle nested categories
    const categorySideBarRef = React.useRef<HTMLDivElement>(null);
    const adminSessionToken = Cookies.get('adminSessionToken');

    // Close both menus on outside click
    const handleOutsideClick = () => {
        // Close the nested menu
        setIsOtherExpanded(false);
        // Close the main sidebar
        onClose();
    };

    useClickOutside(categorySideBarRef, exceptions, handleOutsideClick);

    return (
        <div
            className="flex flex-col gap-5 pt-10 p-5 bg-bgGray bg-opacity-90 border border-black rounded-r-md h-full overflow-scroll"
            ref={categorySideBarRef}
        >
            {/* Main Category Buttons */}
            <div className={`flex-col gap-11 ${isOtherExpanded ? 'hidden sm:flex' : 'flex'}`}>
                <CategoryButton text="Job Roles" category="jobroles" />
                <CategoryButton text="Sectors" category="sectors" />
                <CategoryButton text="Subsectors" category="subsectors" />
                <CategoryButton text="Job Families" category="jobfamilies" />
                <CategoryButton text="Functional Areas" category="functionalareas" />
                {adminSessionToken && (
                    <div className="flex sm:hidden">
                        <CategoryButton text="Pending Jobs" category="pendings" />
                    </div>
                )}
            </div>
    
            {/* Nested Category Buttons show when smaller than sm */}
            <div className={`flex-col gap-11 ${isOtherExpanded ? 'flex sm:hidden' : 'hidden'}`} >
                <CategoryButton text="Job Demands" category="jobdemands" />
                <CategoryButton text="Job Types" category="jobtypes" />
                <CategoryButton text="Skills" category="skills" />
            </div>

            {/* Divider */}
            <div className="border-t border-gray-400 my-2"></div>

            {/* "Other" Button with Nested Categories */}
            <button
                className="bg-buttonGreen hover:bg-buttonGreenHover active:bg-buttonGreenActive transform transition-transform duration-300 hover:scale-105 rounded-md p-6 w-full text-xl relative flex items-center justify-center"
                onClick={() => setIsOtherExpanded(!isOtherExpanded)}
            >
                <span className="text-center">{isOtherExpanded ? 'Return' : 'Other'}</span>
                <span className="text-2xl font-bold absolute right-7 rotate-90 sm:rotate-0">
                    {isOtherExpanded ? '◀' : '▶'}
                </span>
            </button>

            {/* Nested Category Buttons show when larger than sm */}
            {isOtherExpanded && (
                <div className="absolute sm:left-full bottom-10 bg-bgGray bg-opacity-95 border border-black rounded-md p-4 w-56 hidden sm:flex flex-col gap-3 shadow-lg z-50">
                    <CategoryButton text="Job Demands" category="jobdemands" />
                    <CategoryButton text="Job Types" category="jobtypes" />
                    <CategoryButton text="Skills" category="skills" />
                </div>
            )}
        </div>
    );
};

export default CategorySideBar;