import axios from 'axios';


const getJobSectors = async () => {
    try {
        const response = await axios.get('http://localhost:3001/api/sectors');
        const sectors = arrayToOptions(response.data.map((sector: { SECTOR_NAME: string }) => sector.SECTOR_NAME));
        console.log('Sectors:', sectors);
        return sectors;
    } catch (error) {
        console.error('Error fetching sectors:', error);
        return [];
    }
};

const getJobSubsectors = () => {
    let subsectors
    fetch('http://localhost:3001/api/subsectors')
        .then(response => response.json())
        .then(data => subsectors = arrayToOptions(data.map((subsector: { SUBSECTOR_NAME: string }) => subsector.SUBSECTOR_NAME)));
    return subsectors;
}


const getFunctionalAreas = () => {
    let functionalAreas;
    fetch('http://localhost:3001/api/func_area')
        .then(response => response.json())
        .then(data => functionalAreas = arrayToOptions(data.map((funcArea: { JOB_FUNC_AREA_NAME: string }) => funcArea.JOB_FUNC_AREA_NAME)));
    return functionalAreas;
}

const getJobFamilies = () => {
    let jobFamilies;
    const result = fetch('http://localhost:3001/api/jobfamily')
        .then(response => response.json())
        .then(data => jobFamilies = arrayToOptions(data.map((jobFamily: { JOB_FAM_NAME: string }) => jobFamily.JOB_FAM_NAME)));;
    return jobFamilies;
}

const getJobRoles = async () => {
    try {
        const response = await axios.get('http://localhost:3001/api/jobroles');
        const jobRoles = arrayToOptions(response.data.map((jobRoles: { JOB_TITLE: string }) => jobRoles.JOB_TITLE));
        return jobRoles;
    } catch (error) {
        console.error('Error fetching sectors:', error);
        return [];
    }
};

const arrayToOptions = (names: string[]) => {
    return names.map((name) => ({
        value: name,
        label: name,
    }));
};

export { getJobSectors, getJobSubsectors, getFunctionalAreas, getJobFamilies, getJobRoles };
