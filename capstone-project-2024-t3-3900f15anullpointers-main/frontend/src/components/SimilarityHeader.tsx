import React from 'react';

// Shows a similarity header with a similarity score and title in expanded view
interface SimilarityHeaderProps {
    similarity_score: number;
    title: string;
    setDualFormShow: (show: boolean) => void;
    formType?: string;
}

const SimilarityHeader: React.FC<SimilarityHeaderProps> = ({ similarity_score, title, setDualFormShow, formType }) => {
    return (

        <div className={`flex flex-col sm:flex-row sm:gap-1 text-lg sm:text-xl font-normal mb-4 ${formType === 'add' ? 'hidden' : ''}`} >
            <div className='flex gap-1'>
                Similarity: 
                <u className="hover:text-textHover" onClick={() => setDualFormShow(true)}>{similarity_score ? similarity_score : "Calculating..."}</u> 
            </div>
            ({title})
        </div>
    );
}

export default SimilarityHeader;