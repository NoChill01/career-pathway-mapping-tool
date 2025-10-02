const dataMapToArray = (data: any[], category: string) => {
    switch (category) {
        case 'sectors':
            return data.map((sector: { Name: string }) => sector.Name);
        case 'subsectors':
            return data.map((subsector: { Name: string }) => subsector.Name);
        case 'functionalareas':
            return data.map((funcArea: { Name: string }) => funcArea.Name);
        case 'jobfamilies':
            return data.map((jobFamily: { Name: string }) => jobFamily.Name);
        case 'jobroles':
            return data.map((jobRoles: { Job_Title: string }) => jobRoles.Job_Title);
        case 'jobdemands':
            return data.map((demand: { Name: string }) => demand.Name);
        case 'jobtypes':
            return data.map((jobTypes: { Name: string }) => jobTypes.Name);
        case 'skills':
            return data.map((skills: { Name: string }) => skills.Name);
        default:
            console.error('Invalid category:', category);
            return [];
    }
};

const arrayToOptions = (names: string[]) => {
    return names.map((name) => ({
        value: name,
        label: name,
    }));
};

// conversts the data to options for the dropdown or select components
const dataToOptions = (data: any[], category: string) => {
    const array = dataMapToArray(data, category);
    return arrayToOptions(array);
}

export default dataToOptions;