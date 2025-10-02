import { handleDataRetrieve } from "../routes";
import dataToOptions from "./dataToOptions";
import { processData } from "./processData";

const types = ['sectors', 'jobroles', 'subsectors', 'jobfamilies', 'functionalareas', 'skills', 'jobtypes', 'jobdemands'];

export const setOptionsFromCategory = async (category: string, setOptions: any) => {
    try {
        const data = await handleDataRetrieve(category);
        const options = dataToOptions(data, category);
        setOptions((prevOptions: any) => ({ ...prevOptions, [category]: options }));
    } catch (error) {
        console.error('Error fetching data:', error);
    }
}

// this fetches data and updates form options alongside form data
export const fetchData = async (endpoints: string[], setOptions: any, category: string, formType: string, id: string | undefined, updateFormDataWrapper: any) => {
    try {
        const data = await Promise.all(endpoints.map(endpoint => handleDataRetrieve(endpoint)));
        const newOptions = data.map((data, index) => dataToOptions(data, endpoints[index]));

        if (setOptions) {
            setOptions((prevOptions: any) => {
                const updatedOptions = { ...prevOptions };
                newOptions.forEach((option, index) => {
                    updatedOptions[endpoints[index]] = option;
                });
                return updatedOptions;
            });
        }
        
        if ((formType === "approve" || formType === "view") && id) {
            const formData = await handleDataRetrieve(category, id);
            updateFormDataWrapper(formData);
        }
    } catch (error) {
        console.error('Error fetching data:', error);
    }
};

// update the form data and the initial data state
export const updateFormData = (data: any, type: string, setFormData: React.Dispatch<any>, setInitalData: React.Dispatch<any>) => {
    if (!types.includes(type)) {
        throw new Error(`Invalid type: ${type}`);
    }
    const processedData = processData(data, type);

    setFormData(processedData);
    setInitalData(processedData);
};