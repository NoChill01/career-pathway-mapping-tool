import { handleDataRetrieve } from "../routes"
import { saveAs } from "file-saver";
import Papa from "papaparse";
import { toast } from "react-toastify";

// this function will create a CSV string from an array of objects
export const createCsv = async (category: string, data?: any) => {
    try {
        let response = data;
        if (!data) {
            response = await handleDataRetrieve(category);
        }
        const csv = convertToCsv(response);
        const blob = new Blob([csv], { type: 'text/csv;charset=utf-8' });
        saveAs(blob, `${category}.csv`);
        toast.success('Data exported successfully');
    } catch (error) {
        console.error('Error fetching data:', error);
        toast.error('Error exporting data');
    }
}

// a function to read a CSV file and the parse its contents
const convertToCsv = (data: Array<Record<string, any>>) => {
    const headers = Object.keys(data[0]);
    const csvRows = [headers.join(",")];

    for (const row of data) {
        const values = headers.map((header) => {
            const value = row[header];
            return typeof value === "string" ? `"${value}"` : value;
        });
        csvRows.push(values.join(","));
    }

    return csvRows.join("\n");
}

export const readCsv = (file: File): Promise<any> => {
    return new Promise((resolve, reject) => {
        Papa.parse(file, {
            header: true,
            skipEmptyLines: true,
            complete: (result) => {
                return resolve(result.data)
            },
            error: (error) => {
                toast.error('Error reading CSV file');
            }
        })
    })
}
