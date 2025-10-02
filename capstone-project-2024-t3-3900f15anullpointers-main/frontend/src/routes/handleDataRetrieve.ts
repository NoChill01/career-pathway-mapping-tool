import axios from "axios";
import { categoryTableEndpoints } from "../utils/categoryMap";

/**
 * Function to construct the URL based on the category and id
 */
const constructUrl = (category: string, id?: string): string | null => {
  const baseUrl = 'http://localhost:3001/api/';
  const endpoint = categoryTableEndpoints[category];

  if (!endpoint) {
    console.error('Invalid category:', category);
    return null;
  }

  let url = baseUrl + endpoint;

  if (category === 'jobroles') {
    url += id ? `/id/${id}` : '/true';
  } else if (id) {
    url += `/${id}`;
  }

  return url;
};

/**
 * Function to handle the data retrieval
 * fetch the data from the backend based on the category and id
 */
const handleDataRetrieve = async (category: string, id?: string) => {

  const url = constructUrl(category, id);

  if (!url) return;

  try {
    const response = await axios.get(url);
    return response.data;
  } catch (error) {
    console.error('Error fetching data:', error);
  }
};

export default handleDataRetrieve;
