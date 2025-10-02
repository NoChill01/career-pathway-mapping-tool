// FILE: FormFactory.tsx

import React from 'react';
import JobForm from './JobForm';
import SkillsForm from './SkillsForm';
import JobTypeForm from './JobTypeForm';
import JobDemandForm from './JobDemandForm';
import JobFamilyForm from './JobFamily';
import FunctionalAreaForm from './FunctionalAreaForm';
import SubsectorForm from './SubsectorForm';
import SectorForm from './SectorForm';

interface FormProps {
    editable: boolean;
    id: string | undefined;
    setEditable: (editable: boolean) => void;
    formType: string;
    handleFunctionStates: any;
    onSuccess?: (data: any) => void;
    setRequired: (required: boolean) => void;
    inDualForm?: boolean;
}

// Form Factory
const FormFactory: React.FC<FormProps & { category: string }> = (props) => {
    const { category, ...formProps } = props;

    switch (category) {
        case 'jobroles':
            return <JobForm {...formProps} />;
        case 'skills':
            return <SkillsForm {...formProps} />;
        case 'jobtypes':
            return <JobTypeForm {...formProps} />;
        case 'jobdemands':
            return <JobDemandForm {...formProps} />;
        case 'jobfamilies':
            return <JobFamilyForm {...formProps} />;
        case 'functionalareas':
            return <FunctionalAreaForm {...formProps} />;
        case 'subsectors':
            return <SubsectorForm {...formProps} />;
        case 'sectors':
            return <SectorForm {...formProps} />;
        default:
            return null;
    }
};

export default FormFactory;