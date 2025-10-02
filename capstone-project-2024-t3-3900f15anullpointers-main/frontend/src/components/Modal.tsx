import React, { ReactNode } from "react";
import '../stylesheets/Tailwind.css';
import useClickOutside from "../hooks/useClickOutside";

// Popup component showne based off 'show'
interface ModalProps {
    onClose: () => void;
    show: boolean
    children: ReactNode;
    size?: 'small' | 'large' | 'full';
}

const Modal: React.FC<ModalProps> = ({ show, onClose, children, size = 'large' }) => {
    const modalRef = React.useRef<HTMLDivElement>(null);
    useClickOutside(modalRef, [], onClose);
    if (!show) {
        return null
    }
    
    return (
        <div className='fixed inset-0 bg-gray-600 bg-opacity-50 flex flex-col justify-end lg:justify-center items-center z-50'>
            <div className={`relative overflow-scroll bg-bgGray rounded-lg shadow-lg border-4 h-[90%] lg:h-auto lg:max-h-[90%] ${
                size === 'small' ? 'w-2/6': size === 'large' ? 'w-full lg:w-3/4' : size === 'full' ? 'w-full lg:w-[95%]' : 'w-full lg:w-[75%]'
            }`} ref={modalRef}>
                <button className='absolute top-3 right-3 hover:text-textColor text-4xl text-textGray' onClick={onClose}>
                    &times;
                </button>
                <div className='p-6'>{children}</div>
            </div>
        </div>
    );
}

export default Modal;
