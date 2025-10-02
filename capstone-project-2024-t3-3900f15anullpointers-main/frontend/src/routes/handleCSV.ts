import { createCsv, readCsv } from '../utils/csvUtils';
import { handleDataPost } from '../routes';
import { processData } from '../utils/processData';
import React from 'react';
import { toast } from 'react-toastify';

/**
 * Function to handle the download of the csv file
 */
export const handleDownload = (category: string) => {
    createCsv(category);
};

let toastShown = false;

/**
 * Function to handle the upload of the csv file
 * read the csv file and post the data to the backend
 * map the category to the correct category
 * post each row of the data to the backend 
 */
export const handleUpload = async (file: File, category: string) => {
    toastShown = false;
    let selectedCategory = category;
    if (category === "pendings") {
        selectedCategory = "jobroles";
    }
    try {
        const data = await readCsv(file);
        const postPromises = data.map(async (row: any) => {
            const processedData = processData(row, selectedCategory);
            if (selectedCategory === "jobroles") {
                processedData.APPROVAL_STATUS = 0;
            }
            return handleDataPost(selectedCategory, processedData);
        })
        await Promise.all(postPromises);
        if (!toastShown) {
            toastShown = true;
            toast.success('Data upload queued successfully');
        }
        window.location.reload();

    } catch (error) {
        if (!toastShown) {
            toastShown = true;
            toast.error('Error uploading data');
        }
    }
};

/**
 * Custom hook to handle the file upload
 * open the file browser and handle the file change
 */
export const useFileUpload = (category: string) => {
    const fileInputRef = React.useRef<HTMLInputElement>(null);

    const openFileBrowser = () => {
        fileInputRef.current?.click();
    };

    const handleFileChange = async (e: React.ChangeEvent<HTMLInputElement>) => {
        const file = e.target.files ? e.target.files[0] : null;
        if (file) {
            await handleUpload(file, category);
        }
    };

    return { fileInputRef, openFileBrowser, handleFileChange };
};