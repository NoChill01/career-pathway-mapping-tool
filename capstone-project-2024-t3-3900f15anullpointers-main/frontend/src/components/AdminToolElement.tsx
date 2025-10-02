import React from "react";
import "../stylesheets/Tailwind.css";

// Admin buttons to carry out admin tasks
interface AdminToolElementProps {
  onClick: () => void;
  image_ATB: string;
  image_ATB_alt: string;
  scrapping?: boolean;
}

const AdminToolElement: React.FC<AdminToolElementProps> = ({ onClick, image_ATB, image_ATB_alt, scrapping }) => {
  return (
    <div className="flex flex-row-reverse gap-5 items-center">
        <div className="flex justify-center items-center bg-buttonGreen hover:bg-buttonGreenHover active:bg-buttonGreenActive rounded-full size-16 md:size-20 p-3 transform transition-transform duration-300 hover:scale-110">
            {!scrapping && (<img className="" onClick={onClick} src={image_ATB} alt={image_ATB_alt}/> )}
            {scrapping && (
              <svg className="animate-spin h-10 w-10 text-white z-50" xmlns="http://www.w3.org/2000/svg" fill="none" viewBox="0 0 24 24">
                <circle className="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" strokeWidth="4"></circle>
                <path className="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
            )}
        </div>
        <p className="text-xl md:text-2xl font-bold text-textGray">{image_ATB_alt}</p>
    </div>
  );
};

export default AdminToolElement;