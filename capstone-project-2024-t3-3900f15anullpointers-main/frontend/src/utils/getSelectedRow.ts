import { AgGridReact } from 'ag-grid-react';

// get a specific selected row from the table viewed in the grid
export const getSelectedRow = (gridRef: React.RefObject<AgGridReact>) => {
    let selectedIds: number[] = [];
    if (gridRef.current) {
        const selectedNodes = gridRef.current.api.getSelectedNodes();
        const selectedData = selectedNodes.map(node => node.data);
        selectedIds = selectedData.map(data => data.ID);
    } else { 
        throw new Error("Error in the grid reference.");
    }
    if (selectedIds.length === 0) {
        throw new Error("No row is selected.");
    }
    return selectedIds;
}