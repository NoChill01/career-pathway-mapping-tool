import React, { useMemo } from "react";
import { AgGridReact } from "ag-grid-react";
import { ColDef, RowSelectionOptions } from "ag-grid-community";
import "ag-grid-community/styles/ag-grid.css";
import "ag-grid-community/styles/ag-theme-quartz.css";
import "../stylesheets/Tailwind.css";
import { setAutoSizeStrategy, handleGridSizeChanged } from "../utils/gridUtils";

interface ExtendedColDef extends ColDef {
  children?: ExtendedColDef[];
}

// DataGrid component that displays the data grid
interface DataGridProps {
  gridRef: React.RefObject<AgGridReact>;
  rowData: any[];
  columnDefs: ExtendedColDef[];
  category?: string;
  isDarkMode?: boolean;
  isMultipleRowSelection?: boolean;
}

const CHILDREN_COUNT_THRESHOLD = 5;

const DataGrid: React.FC<DataGridProps> = ({ gridRef, rowData, columnDefs, category, isDarkMode, isMultipleRowSelection }) => {

  const [isMobile, setIsMobile] = React.useState(window.innerWidth < 768);

  const isCompactTable = category === "jobdemands" || category === "jobtypes";
  const isSkillsTable = category === "skills";

  // Column definition for tables with many columns
  const columnDefsTC = useMemo(() => {
    return columnDefs.map(colDef => ({
      ...colDef,
      maxWidth: 100,
      filter: 'agTextColumnFilter'
    }));
  }, [columnDefs]);

  // Column definition for tables with fewer columns
  const columnDefsFG = useMemo(() => {
    return columnDefs.map(colDef => ({
      ...colDef,
      filter: 'agTextColumnFilter'
    }));
  }, [columnDefs]);

  // Row selection options for the data grid
  const rowSelection = useMemo<
    RowSelectionOptions | "single" | "multiple"
  >(() => {
    return {
      mode: "multiRow",
    };
  }, []);

  // Count the number of children in the column
  const countChildren = (columnDefs: ExtendedColDef[]): number => {
    return columnDefs.reduce((count, colDef) => {
      if (colDef.children) {
        return count + colDef.children.length;
      }
      return count;
    }, 0);
  };

  const totalChildren = countChildren(columnDefs);

  // onGridSizeChanged is called when the grid is resized
  const onGridSizeChanged = handleGridSizeChanged(gridRef, totalChildren, CHILDREN_COUNT_THRESHOLD, setIsMobile);

  return (
    <div 
      data-testid="data-grid"
      className={`w-full h-full z-0 
        ${ isCompactTable ? 'max-w-2xl mx-auto' : ''}
        ${ isSkillsTable ? 'max-w-5xl mx-auto' : 'w-full h-full'}
        ${isDarkMode ? 'ag-theme-quartz-dark' : 'ag-theme-quartz'}`}
    >
      <AgGridReact
        ref={gridRef}
        rowData={rowData}
        columnDefs={totalChildren > CHILDREN_COUNT_THRESHOLD ? columnDefsTC : columnDefsFG}
        autoSizeStrategy={setAutoSizeStrategy(totalChildren, CHILDREN_COUNT_THRESHOLD)()}
        onGridSizeChanged={onGridSizeChanged}
        colResizeDefault='shift'
        headerHeight={60}
        domLayout={isCompactTable ? 'autoHeight' : 'normal' }
        rowSelection={isMultipleRowSelection ? rowSelection : "single"}
        // when screen size is less than sm, disable pagination
        pagination={!isMobile}
        paginationAutoPageSize={true}
      />
    </div>
  );
};

export default DataGrid;