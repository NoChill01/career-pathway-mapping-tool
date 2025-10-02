import axios from 'axios';
import Cookies from 'js-cookie';
import { toast } from 'react-toastify';
import { createCsv } from '../utils/csvUtils';

let toastShown = false;

/**
 * Function to check the status of the web scraping
 * if respone is 200, show toast and create csv file if there are any jobs that couldn't be added
 * if response is 202, it means the web scraping is still in progress
 */
export const checkScrapeStatus = async () => {
  try {
    const response = await axios.get('http://localhost:3001/api/webscraper/check_status');
    if (response && response.status === 200) {
      if (!toastShown) {
        // after receiving the response for the first time, show the toast
        toastShown = true;
        toast.success('Web Scraping Completed.');
        const couldnt_add = response.data;
        // if there are any jobs that couldn't be added, create a csv file
        if (couldnt_add["len"] > 0)
          createCsv('Unable to be added', couldnt_add["couldnt_add"]);
        setTimeout(() => {
          toast.info('Check the data from the Pending Jobs tab.');
        }, 500);
        setTimeout(() => {
          Cookies.remove('webScrape');
        }, 1000);
      }
      return true;
    } else if (response.status === 202) {
      // if the response is 202, it means the web scraping is still
      if (!Cookies.get('webScrape')) {
        return true;
      }
      return false;
    } else {
      throw new Error('Web scraping failed');
    }
  } catch (error) {
    console.error('Web scraping failed', error);
    return true; 
  }
}

/**
 * Function to handle the web scraping
 * if the webScrape is 'start', show toast and set the cookie to 'processing'
 * then check the status of the web scraping every 10 seconds
 */
export const handleCheckWebScrape = async (webScrape: string) => {
  toastShown = false;
  if (webScrape === "start") {
    toast.success('Start Auto Web Scraping');
    setTimeout(() => {
      Cookies.set('webScrape', 'processing');
    }, 1000);
  }

  const initialCheck = await checkScrapeStatus();
  if (initialCheck) return;

  const intervalId = setInterval(async () => {
    const statusChecked = await checkScrapeStatus();
    if (statusChecked) {
      clearInterval(intervalId);
    }
  }, 10000);

  return () => clearInterval(intervalId);
}

export default handleCheckWebScrape;