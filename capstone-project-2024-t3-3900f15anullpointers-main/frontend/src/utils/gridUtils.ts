import { GridSizeChangedEvent } from "ag-grid-community";
import { SizeColumnsToContentStrategy, SizeColumnsToFitGridStrategy } from "ag-grid-community";

// just a utility function that handles grid size changes
export const handleGridSizeChanged = (
    gridRef: React.RefObject<any>,
    totalChildren: number,
    CHILDREN_COUNT_THRESHOLD: number,
    setIsMobile: React.Dispatch<React.SetStateAction<boolean>>
) => {
    return (event: GridSizeChangedEvent) => {
        document.documentElement.clientWidth <= 768 ? setIsMobile(true) : setIsMobile(false);
        if (gridRef.current && totalChildren <= CHILDREN_COUNT_THRESHOLD) {
            // if the size of the screen reach the nd breakpoint, resize the columns to fit the grid
            if (event.clientWidth > 768 || totalChildren === 1) {
                gridRef.current.api.sizeColumnsToFit();
            } else {
                gridRef.current.api.autoSizeAllColumns();
            }
        }
    };
};


export const autoSizeStrategyFG = (): SizeColumnsToFitGridStrategy => {
    return {
        type: 'fitGridWidth'
    };
};

export const autoSizeStrategyTC = (): SizeColumnsToContentStrategy => {
    return {
        type: 'fitCellContents'
    };
};

// this function determines the auto size strategy based on the total number of children
export const setAutoSizeStrategy = (totalChildren: number, CHILDREN_COUNT_THRESHOLD: number) => {
    if (document.documentElement.clientWidth <= 768 && totalChildren !== 1) { return autoSizeStrategyTC; }
    if(CHILDREN_COUNT_THRESHOLD === -1 ) { return autoSizeStrategyTC; }
    return totalChildren <= CHILDREN_COUNT_THRESHOLD ? autoSizeStrategyFG : autoSizeStrategyTC;
}