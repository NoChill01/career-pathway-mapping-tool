// just a utility function to strip the necessary data from the given dataset
const dataStrip = (data: any) => {
    let strippedData: any[] = [];
    for (let i = 0; i < data.length; i++) {
        let strippedEntry: { [key: string]: any } = {};
        for (let key in data[i]) {
            let value = data[i][key];
            if (value === null) {
                value = '';
            }
            if (typeof value !== 'string') {
                strippedEntry[key] = value;
                continue;
            }
            // separate the value by ` | `
            strippedEntry[key] = value.split(' | ');
            strippedEntry[key] = strippedEntry[key].join(', ');
        }
        strippedData.push(strippedEntry);
    }
    return strippedData;
}

export default dataStrip;




