import React, { useState, useEffect } from 'react';
import handleWebScrape from '../../routes/handleWebScrape';
import Cookies from 'js-cookie';
import { toast } from 'react-toastify';

// Form to enter attributes for web scraping
interface WebScrapeFormProps {
    ishandleSubmit: boolean;
}

const WebScrapeForm: React.FC<WebScrapeFormProps> = ({ ishandleSubmit }) => {
    const [formData, setFormData] = useState<{ pages: number, similarityThreshold: number }>({
        pages: 1,
        similarityThreshold: 70
    });

    // Handle form submission
    useEffect(() => {
        if (ishandleSubmit) {
            handleWebScrape(formData.pages, formData.similarityThreshold);
            Cookies.set('webScrape', 'start');
            toast.info('Preparing to scrape web pages. Please wait...');
            setTimeout(() => {
                window.location.reload();
            }, 3000);
        }
    }, [ishandleSubmit, formData]);

    return (
        <div className='text-textGray'>
            <div className='text-xl font-bold mb-4'>
                <h2>Web Scraping</h2>
            </div>
            <form className='flex flex-col sm:flex-row gap-4' data-testid='web-scrape-form'>
                <div className='flex flex-1 flex-col gap-7 sm:gap-5'>
                    <div className='flex flex-col'>
                        <label className='font-medium' htmlFor='pages'>Number of Pages need to Scrape</label>
                        <input
                            type='number'
                            id='pages'
                            name='pages'
                            value={formData.pages}
                            max={10}
                            min={1}
                            onChange={(e) => setFormData({ ...formData, pages: Number(e.target.value) })}
                            onKeyDown={(e) => { if (e.key !== 'ArrowUp' && e.key !== 'ArrowDown') {
                                        e.preventDefault();}}}
                            required
                            className='border border-black rounded-md p-2 mt-1 cursor-not-allowed'
                        />
                    </div>
                    <div className='flex flex-1 flex-col'>
                        <div className='flex justify-between'>
                            <label className='font-medium' htmlFor='similarity-threshold'>Similarity Threshold (0% - 100%)</label>
                            <span className='text-md font-bold'>{formData.similarityThreshold}%</span>
                        </div>
                        <input
                            type='range'
                            id='similarity-threshold'
                            name='similarity-threshold'
                            value={formData.similarityThreshold}
                            min={0}
                            max={100}
                            step={1}
                            onChange={(e) => setFormData({ ...formData, similarityThreshold: Number(e.target.value)})}
                            required
                            className='border border-black rounded-md p-2 mt-1 accent-rangeColor'
                        />
                    </div>
                </div>
            </form>
        </div>
    );
}

export default WebScrapeForm;