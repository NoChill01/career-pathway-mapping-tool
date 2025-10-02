import React from "react";
import AdminToolElement from "./AdminToolElement";
import image_backB from "../resources/backbutton.png";
import image_autoS from "../resources/AutoScrape.png";
import image_add from "../resources/AddButton.png";
import image_delete from "../resources/DeleteButton.png";
import image_upload from "../resources/UploadButton.png"
import image_download from "../resources/DownloadButton.png";
import useClickOutside from "../hooks/useClickOutside";
import Cookies from "js-cookie";
import { checkScrapeStatus } from "../routes/handleCheckWebScrape";

// Bar to show admin buttons
interface AdminToolDashboardProps {
    handleReturnButtonClick: () => void;
    handleAddButtonClick: () => void;
    handleDeleteButtonClick: () => void;
    handleAutoScrapeButtonClick: () => void;
    handleDownloadButtonClick: () => void;
    handleUploadButtonClick: {
        fileInputRef: React.RefObject<HTMLInputElement>;
        openFileBrowser: () => void;
        handleFileChange: (e: React.ChangeEvent<HTMLInputElement>) => Promise<void>;
    };
    onClose: () => void;
    exceptions: React.RefObject<HTMLElement>[];
    selectedCategory: string;
}

const AdminToolDashboard: React.FC<AdminToolDashboardProps> = ({
    handleReturnButtonClick, handleAddButtonClick, handleAutoScrapeButtonClick,
    handleDownloadButtonClick, handleUploadButtonClick, handleDeleteButtonClick,
    onClose, exceptions, selectedCategory
}) => {
    const AdminToolDashboardRef = React.useRef<HTMLDivElement>(null);
    useClickOutside(AdminToolDashboardRef, exceptions, onClose);

    return (
        <div className="flex flex-col-reverse gap-5 p-5 bg-bgGray bg-opacity-90 border border-black rounded-l-lg h-full w-100 z-30" ref={AdminToolDashboardRef}>
            <div>
                <AdminToolElement onClick={handleReturnButtonClick} image_ATB={image_backB} image_ATB_alt="Return" />
            </div>
            {Cookies.get("webScrape") !== "processing" && (
                <AdminToolElement onClick={() => { handleAutoScrapeButtonClick() }} image_ATB={image_autoS} image_ATB_alt="Auto Scrape" />
            )}
            {Cookies.get("webScrape") === "processing" && (
                <AdminToolElement onClick={() => { checkScrapeStatus() }} image_ATB={image_autoS} image_ATB_alt="Scrape Processing" scrapping={true} />   
            )}
            <AdminToolElement onClick={() => { handleDownloadButtonClick() }} image_ATB={image_download} image_ATB_alt="Download CSV" />
            <AdminToolElement onClick={() => { handleUploadButtonClick.openFileBrowser() }} image_ATB={image_upload} image_ATB_alt="Upload CSV" />
            <input type="file" ref={handleUploadButtonClick.fileInputRef} className="hidden" onChange={handleUploadButtonClick.handleFileChange} />
            <AdminToolElement onClick={() => { handleAddButtonClick() }} image_ATB={image_add} image_ATB_alt="Add" />
            <AdminToolElement onClick={() => { handleDeleteButtonClick() }} image_ATB={image_delete} image_ATB_alt="Delete" />
        </div>
    );
}

export default AdminToolDashboard;