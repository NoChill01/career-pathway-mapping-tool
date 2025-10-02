import axios from 'axios';

import Cookies from 'js-cookie';
import { toast } from 'react-toastify';

import { categoryURLMap } from '../utils/categoryMap';

/**
 * Function to handle the deletion of data
 * calling the delete endpoint with the category and id
 */
const handleDataDelete = async (category: string, id: string | undefined, refresh=true) => {
    let url = 'http://localhost:3001/api/';
    if (!categoryURLMap[category]) {
        console.error('Invalid category:', category);
        return;
    }

    url += categoryURLMap[category];

    if (category === 'jobroles') {
        try {
            const response = await axios.delete(`${url}/${id}?job_id=${id}`,
                {
                    headers: {
                        'Authorization': Cookies.get('adminSessionToken'),
                    }
                },
            );
            if (response.status === 200) {
                if (refresh) {
                    Cookies.set("deleteRequest", "true");
                    window.location.reload();
                }
            }
        } catch (error) {
            console.error('Error deleting entry', error);
            toast.error('Error deleting entry');
            return;
        }
    } else {
        try {
            const response = await axios.delete(`${url}/${id}`,
                {
                    headers: {
                        'Authorization': Cookies.get('adminSessionToken'),
                    }
                },
            );
            if (response.status === 200) {
                if (refresh) {
                    Cookies.set("deleteRequest", "true");
                    window.location.reload();
                }
            }
        } catch (error) {
            throw error;
        }
    }
}

export default handleDataDelete
