import React from "react";
import { CustomCellRendererProps } from "ag-grid-react";

interface ExpandedViewRenderProps {
    onExpandedViewClick: (id: string) => void;
}

const ExpandedViewRender = (params: CustomCellRendererProps & ExpandedViewRenderProps) => {
    const Title = params.value;
    const ID = params.data.ID || params.data.SKILL_ID || params.data.JOB_TYPE_ID || params.data.CURR_DEMAND_ID;

    const handleClick = () => {
        // check which column field is being expanded
        params.onExpandedViewClick(ID);
    };

    return (
        <div className="flex justify-between items-center" onClick={handleClick}> 
            <span className="truncate">
                {params.colDef && params.colDef.field === "Similarity_Score" && params.data.Similarity_Score === "" 
                    ? "Calculating..." 
                    : Title}
            </span>
        </div>
    );
};

export default ExpandedViewRender;