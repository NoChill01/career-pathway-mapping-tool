import React, { useEffect, useState } from 'react';
import '../stylesheets/Tailwind.css';
import pending from '../resources/PendingJob.png';
import { handleCategoryParams, handleDataRetrieve } from '../routes';

const PendingJobButton: React.FC = () => {
    const [hasPendingJobs, setHasPendingJobs] = useState(false);

    // Fetch pending jobs and check if there are any
    useEffect(() => {
        const fetchPendingJobs = async () => {
            const data = await handleDataRetrieve("pendings");
            if (data && data.length > 0) {
                setHasPendingJobs(true);
            }
        };

        fetchPendingJobs();
    }, []);

    return (
        <div data-testid="pending-job" className="relative hidden sm:flex">
            <div className=' bg-buttonGreen hover:bg-buttonGreenHover active:bg-buttonGreenActive rounded-full transform transition-transform duration-300 hover:scale-110'>
                <img className="w-10 h-10" onClick={() => handleCategoryParams("pendings")} src={pending} alt="Pending Jobs"/>
            </div>
            {hasPendingJobs && (
            <span className="absolute top-0 right-0 flex h-3 w-3">
                <span className="animate-ping absolute inline-flex h-full w-full rounded-full bg-red-400 opacity-75"></span>
                <span className="relative inline-flex rounded-full h-3 w-3 bg-red-500"></span>
            </span>
            )}
        </div>
    );
}

export default PendingJobButton;