import Cookies from 'js-cookie';
import handleHomeRoute from './handleHomeRoute';

const handleLogout = () => {
    Cookies.remove('adminSessionToken');
    Cookies.set('successLogout', 'true');
    handleHomeRoute();
}

export default handleLogout;