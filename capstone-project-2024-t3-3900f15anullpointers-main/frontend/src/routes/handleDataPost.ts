import axios from 'axios';
import Cookies from 'js-cookie';
import { toast } from 'react-toastify';
import { categoryURLMap } from '../utils/categoryMap';

let toastShown = false;

/**
 * Function to handle the post request
 * post the data to the backend based on the category
 * handle the error of duplicated entry
 */
const handleDataPost = async (category: string, data: Record<string, any>) => {
    toastShown = false;
    let url = 'http://localhost:3001/api/';

    if (!categoryURLMap[category]) {
        console.error('Invalid category:', category);
        return;
    }

    url += categoryURLMap[category];

    try {
        const response = await axios.post(url, data,
            {
                headers: {
                    'Authorization': Cookies.get('adminSessionToken'),
                }
            },

        );
        if (response.status === 200) {
            Cookies.set("postRequest", "true");
            return response.data;
        } else {
            throw new Error('Unexpected response status');
        }
    } catch (error) {
        if (axios.isAxiosError(error) && error.response?.status === 400) {
            if (!toastShown) {
                toastShown = true;
                toast.error('Duplicated entry');
            }
            throw new Error('Duplicated entry');
        } else {
            if (!toastShown) {
                toastShown = true;
                toast.error('Error sending data: ' + (error as Error).message);
            }
            throw error;
        }
    }
}

export default handleDataPost