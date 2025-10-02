import axios from 'axios';
import { categoryURLMap } from '../utils/categoryMap';
import Cookies from 'js-cookie';
import { toast } from 'react-toastify';

/**
 * Function to check if there are any changes in the data
 */
const hasChanges = (data: any, compareData: any): boolean => {
    for (const key in data) {
        if (Array.isArray(data[key])) {
            if (data[key].length !== compareData[key].length || !data[key].every((val: any, index: number) => val === compareData[key][index])) {
                return true;
            }
        } else if (data[key] !== compareData[key]) {
            return true;
        }
    }
    return false;
};

/**
 * Function to handle the put request
 * if there are no changes, return
 * else, send the put request to the backend with id based on the category
 */
const handleDataPut = async (category: string, data: any, compareData: any, id: string | undefined) => {
    console.log('category:', category, 'data:', data, 'compareData:', compareData);
    if (data === null || compareData === null || id === undefined) {
        return;
    }


    if (!hasChanges(data, compareData)) {
        console.log('No changes');
        return;
    }

    const processedData = { ...data };

    console.log('Processed data for PUT request:', processedData);

    if (!categoryURLMap[category]) {
        console.error('Invalid category:', category);
        return;
    }

    try {
        const response = await axios.put(`http://localhost:3001/api/${categoryURLMap[category]}/${id}`, processedData,
            {
                headers: {
                    'Authorization': Cookies.get('adminSessionToken'),
                    'Content-Type': 'application/json'
                }
            },
        );
        console.log('PUT response:', response);
        if (response.status === 200) {
            Cookies.set("putRequest", "true");
        }
        window.location.reload();
    } catch (error) {
        toast.error('Error sending data');
    }
};
export default handleDataPut;