import axios from 'axios';
import Cookies from 'js-cookie';
import handleHomeRoute from './handleHomeRoute';
import { toast } from 'react-toastify';

/**
 * Function to handle the login post request
 */
const handleLoginPOST = async (username: string, password: string) => {
    const invalidCredentials = () => toast.error('Invalid credentials');
    let cookie = Cookies.get('adminSessionToken');
    if (cookie === undefined) {
        cookie = "";
    }
    try {
        const response = await axios.post('http://localhost:3001/api/login/', {
            username: username,
            password: password,
            token: cookie
        })
        if (response.data.token) {
            Cookies.set('adminSessionToken', response.data.token, { expires: (1 / 1440) * 30 }); // 1 minutes = 1/1440 of a day
            console.log('Session token set:', response.data.token);
            Cookies.set('validCredentials', 'true');
            // redirect to landing page
            handleHomeRoute();
        } else {
            invalidCredentials();
        }
    } catch (error) {
        invalidCredentials();
    }
};

export default handleLoginPOST;