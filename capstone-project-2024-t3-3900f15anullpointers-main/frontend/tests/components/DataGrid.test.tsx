import { render, screen, cleanup, fireEvent } from '@testing-library/react';
import DataGrid from '../../src/components/DataGrid';
import { autoSizeStrategyFG, autoSizeStrategyTC, handleGridSizeChanged } from '../../src/utils/gridUtils';

vi.mock('../../src/utils/gridUtils.ts', () => ({
    autoSizeStrategyFG: vi.fn(() => ({ type: 'fitGridWidth' })),
    autoSizeStrategyTC: vi.fn(() => ({ type: 'fitCellContents' })),
    setAutoSizeStrategy: vi.fn((totalChildren, CHILDREN_COUNT_THRESHOLD) => {
        return totalChildren <= CHILDREN_COUNT_THRESHOLD ? autoSizeStrategyFG : autoSizeStrategyTC;
    }),
    handleGridSizeChanged: vi.fn(),
}));

describe('DataGrid', () => {

    beforeEach(() => {
        vi.clearAllMocks();
    });

    afterEach(() => {
        cleanup();
    });

    const renderDataGrid = (rowData: any[], columnDefs: any[], category?: string) => {
        const gridRef = { current: { api: { sizeColumnsToFit: vi.fn() } } };
        render(<DataGrid rowData={rowData} columnDefs={columnDefs} category={category} gridRef={gridRef} />);
    };

    it('should render the table with given rowData and columnDefs', () => {
        const rowData = [
            { id: 1, name: 'John Doe', age: 30 },
            { id: 2, name: 'Jane Doe', age: 25 },
        ];
        const columnDefs = [{
            headerName: 'Test Table',
            children: [
                { headerName: 'ID', field: 'id' },
                { headerName: 'Name', field: 'name' },
                { headerName: 'Age', field: 'age' },
            ]
        }];
        renderDataGrid(rowData, columnDefs);
        expect(screen.getByText('ID')).toBeInTheDocument();
        expect(screen.getByText('Name')).toBeInTheDocument();
        expect(screen.getByText('Age')).toBeInTheDocument();
        expect(screen.getByText('John Doe')).toBeInTheDocument();
        expect(screen.getByText('Jane Doe')).toBeInTheDocument();
        expect(screen.getByText('30')).toBeInTheDocument();
        expect(screen.getByText('25')).toBeInTheDocument();
    });

    it('should render in compact table if category is jobdemands', () => {
        const category = 'jobdemands';
        
        const rowData = [
            { id: 1, name: 'Job Demand 1', description: 'Description 1' },
            { id: 2, name: 'Job Demand 2', description: 'Description 2' },
        ];
        
        const columnDefs = [ {
            headerName: 'Test Table',
            children: [
                { headerName: 'ID', field: 'id' },
                { headerName: 'Name', field: 'name' },
                { headerName: 'Description', field: 'description' },
            ]
        }];

        renderDataGrid(rowData, columnDefs, category);
        const dataGrid = screen.getByTestId('data-grid');
        expect(dataGrid).toHaveClass('max-w-2xl');
    });

    it('should render in compact table if category is jobtypes', () => {
        const category = 'jobtypes';
        
        const rowData = [
            { id: 1, name: 'Job Demand 1', description: 'Description 1' },
            { id: 2, name: 'Job Demand 2', description: 'Description 2' },
        ];
        
        const columnDefs = [{
            headerName: 'Test Table',
            children: [
                { headerName: 'ID', field: 'id' },
                { headerName: 'Name', field: 'name' },
                { headerName: 'Description', field: 'description' },
            ]
        }];

        renderDataGrid(rowData, columnDefs, category);
        const dataGrid = screen.getByTestId('data-grid');
        expect(dataGrid).toHaveClass('max-w-2xl');
    });

    it('should render the table using autoSizeStrategyFG when number of column <= THRESHOLD', () => {
        const columnDefs = [{
            headerName: 'Test Table',
            children: [
                { headerName: 'ID', field: 'id' },
                { headerName: 'Name', field: 'name' },
                { headerName: 'Age', field: 'age' },
            ],
        }];

        const rowData = [
            { id: 1, name: 'John Doe', age: 30 },
            { id: 2, name: 'Jane Doe', age: 25 },
        ];

        renderDataGrid(rowData, columnDefs);
        expect(autoSizeStrategyFG).toHaveBeenCalled();
        expect(autoSizeStrategyTC).not.toHaveBeenCalled();
    });

    it('should render the table using autoSizeStrategyTC when number of column > THRESHOLD', () => {
        const columnDefs = [{
            headerName: 'Test Table',
            children: [
                { headerName: 'ID', field: 'id' },
                { headerName: 'Name', field: 'name' },
                { headerName: 'Age', field: 'age' },
                { headerName: 'Address', field: 'address' },
                { headerName: 'Phone', field: 'phone' },
                { headerName: 'Email', field: 'email'}
            ],
        }];

        const rowData = [
            { id: 1, name: 'John Doe', age: 30, address: '123 Main St', phone: '123-456-7890', email: 'asdf@example.com' },
            { id: 2, name: 'Jane Doe', age: 25, address: '456 Elm St', phone: '987-654-3210' , email: 'qwer@example.com' },
        ];

        renderDataGrid(rowData, columnDefs);
        expect(autoSizeStrategyFG).not.toHaveBeenCalled();
        expect(autoSizeStrategyTC).toHaveBeenCalled();
    });

    it('should call sizeColumnsToFit when grid is resized and number of column <= THRESHOLD', async () => {
        const columnDefs = [{
            headerName: 'Test Table',
            children: [
                { headerName: 'ID', field: 'id' },
                { headerName: 'Name', field: 'name' },
                { headerName: 'Age', field: 'age' },
            ],
        }];

        const rowData = [
            { id: 1, name: 'John Doe', age: 30 },
            { id: 2, name: 'Jane Doe', age: 25 },
        ];

        renderDataGrid(rowData, columnDefs);
        const dataGrid = screen.getByTestId('data-grid');
        fireEvent.resize(dataGrid);
        expect(handleGridSizeChanged).toHaveBeenCalled();
    });

});