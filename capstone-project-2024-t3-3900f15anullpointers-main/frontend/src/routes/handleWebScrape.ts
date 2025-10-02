import axios from 'axios';
import Cookies from 'js-cookie';

/**
 * Function to handle the web scraping post request
 */
const handleWebScrape = async (pages: number, threshold: number) => {
    let cookie = Cookies.get('adminSessionToken');
    if (cookie === undefined) {
        cookie = "";
    }
    try {
        const response = await axios.post('http://localhost:3001/api/webscraper/', {
            NUM_PAGES: pages,
            SIMILARITY_THRESHOLD: threshold / 100,
            token: cookie
        });
        return response;
    } catch (error) {
        throw error;
    }
};

export default handleWebScrape;