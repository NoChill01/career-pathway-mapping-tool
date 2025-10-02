import handleDataDelete  from './handleDataDelete';
/**
 * Function to handle the deletion of multiple rows
 * iterate through the rowIds and delete the entries
 */
const handleMultiRowDelete = async (selectedCategory: string, rowIds: any[]) => {
    try {
        if (selectedCategory === 'pendings') {
            selectedCategory = 'jobroles';
        }
        for (const rowId of rowIds) {
            await handleDataDelete(selectedCategory, rowId.toString(), false);
        }
        return true;
    } catch (error) {
        throw new Error('Error deleting entries');
    }
}

export default handleMultiRowDelete;