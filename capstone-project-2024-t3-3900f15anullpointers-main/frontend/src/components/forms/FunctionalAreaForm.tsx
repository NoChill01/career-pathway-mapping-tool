import React, { useEffect, useState, useCallback } from "react";
import Select from "react-select"
import { fetchData, updateFormData, setOptionsFromCategory } from "../../utils/formUtils";
import { handleDataPost, handleDataPut, handleDataDelete } from "../../routes";
import AddNewButton from "../AddNewButton";
import DualForm from "../DualForm";
import SimilarityHeader from "../SimilarityHeader";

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

const FunctionalAreaForm: React.FC<FormProps> = ({ editable, id, setEditable, formType, handleFunctionStates, onSuccess, setRequired, inDualForm }) => {

  // Options for Select Components
  const [options, setOptions] = useState<{ [key: string]: { value: string; label: string; }[] }>({
    jobfamilies: [],
    jobroles: []
  });

  // Initial Form Data for View/Edit
  const [initialData, setInitialData] = useState<any>(null);

  // Form Data
  const [formData, setFormData] = useState<any>({
    JOB_FUNC_AREA_NAME: "",
    JOB_FUNC_AREA_DESC: "",
    JOBFAM: [],
    JOB_ROLES: [],
    SIMILARITY_SCORE: 0,
    MOST_SIMILAR_JOB_FUNC_AREA: 0,
    MOST_SIMILAR_JOB_FUNC_AREA_NAME: ""
  });

  const [dualFormShow, setDualFormShow] = useState(false);

  // Fetch data from API
  useEffect(() => {
    const updateFormDataWrapper = (functionalareasData: any) => {
      updateFormData(functionalareasData, 'functionalareas', setFormData, setInitialData);
    };

    fetchData(['jobfamilies', 'jobroles'], setOptions, 'functionalareas', formType, id, updateFormDataWrapper);
  }, [formType, id]);


// Add new job family to the form
  const handleJobFamilySuccess = (newJobFamily: any) => {
    setOptions((prevOptions) => ({
      ...prevOptions,
      jobfamilies: [...prevOptions.jobfamilies, {
        value: newJobFamily.JOB_FAM_NAME,
        label: newJobFamily.JOB_FAM_NAME
      }]
    }));
  }
// Add new job role to the form
  const handleJobRoleSuccess = (newJobRole: any) => {
    setOptions((prevOptions) => ({
      ...prevOptions,
      jobroles: [...prevOptions.jobroles, {
        value: newJobRole.JOB_TITLE,
        label: newJobRole.JOB_TITLE
      }]
    }));
  }

  // Submit form data
  const handleSubmit = useCallback(async () => {
    if (formData.JOB_FUNC_AREA_NAME === "") {
      setRequired(false);
      return;
    }
    try {
      const newFunctionalArea = await handleDataPost('functionalareas', formData);
      if (onSuccess) {
        onSuccess(newFunctionalArea);
      }
    } catch (error) {
      console.error('Error submitting funcional area:', error);
    }
  }, [formData, onSuccess, setRequired]);

  // Edit form data
  const handleEdit = useCallback(() => {
    setEditable(true);
  }, [setEditable]);

  // Save form data
  const handleSave = useCallback(async () => {

    handleDataPut("functionalareas", formData, initialData, id);
    setEditable(false);
  }, [formData, initialData, id, setEditable]);

  // Delete form data
  const handleDelete = useCallback(async () => {
    handleDataDelete("functionalareas", id);
  }, [id]);

  // Handle form data changes
  useEffect(() => {
    if (handleFunctionStates.ishandleSubmit) {
      handleSubmit();
      handleFunctionStates.setIshandleSubmit(false);
    }
    if (handleFunctionStates.ishandleEdit) {
      handleEdit();
    }
    if (handleFunctionStates.ishandleSave) {
      handleSave();
    }
    if (handleFunctionStates.ishandleDelete) {
      handleDelete();
    }

  }, [handleDelete, handleEdit, handleSave, handleSubmit, handleFunctionStates]);

  return (
    <div className="text-textGray">
      <SimilarityHeader
        similarity_score={formData.SIMILARITY_SCORE}
        title={formData.MOST_SIMILAR_JOB_FUNC_AREA_NAME}
        setDualFormShow={setDualFormShow}
        formType={formType}
      />
      {dualFormShow && id && ( 
        <DualForm
          category="functionalareas"
          show={true}
          onClose={() => setDualFormShow(false)}
          Id1={id}
          Title1={formData.JOB_FUNC_AREA_NAME}
          Id2={formData.MOST_SIMILAR_JOB_FUNC_AREA}
          Title2={formData.MOST_SIMILAR_JOB_FUNC_AREA_NAME}
        />
      )}
      <form className="flex flex-col sm:flex-row gap-4" data-testid="functionalareas-form">
        <div className="flex flex-1 flex-col gap-7 sm:gap-5">
          <div className="flex flex-1 flex-col">
            <div className="flex items-center justify-between">
              <label className="font-medium" htmlFor="functionalarea-title">Functional Area Name:</label>
              {formType === 'add' && (<p className="text-xs text-red-500">*Required</p>)}
            </div>
            <input
              id="functionalarea-title"
              className="border rounded px-3 py-2 mt-1"
              type="text"
              placeholder=""
              value={formData.JOB_FUNC_AREA_NAME}
              disabled={!editable}
              onChange={(e) => setFormData({ ...formData, JOB_FUNC_AREA_NAME: e.target.value })}
            />
          </div>
          <div className="flex flex-1 flex-col">
            <label className="font-medium" htmlFor="functionalareas-desc">Functional Area Description:</label>
            <textarea
              id="functionalareas-desc"
              className="border rounded px-3 py-2 mt-1"
              rows={2}
              value={formData.JOB_FUNC_AREA_DESC}
              disabled={!editable}
              onChange={(e) => setFormData({ ...formData, JOB_FUNC_AREA_DESC: e.target.value })}
            />
          </div>
        </div>
        <div className="flex flex-1 flex-col gap-7 sm:gap-4">
          <div className="flex flex-1 flex-col">
            <div className="flex items-center justify-between mb-2">
              <label className="font-medium" htmlFor="jobfamilies">Job Families:</label>
              {editable && (<AddNewButton category="jobfamilies" onSuccess={handleJobFamilySuccess} />)}
            </div>
            <Select
              inputId="jobfamilies"
              isMulti
              name="jobfamilies"
              options={options.jobfamilies}
              className="basic-multi-select"
              classNamePrefix="select"
              isSearchable
              placeholder="Select job families..."
              value={options.jobfamilies.filter((option) => formData.JOBFAM.includes(option.value))}
              isDisabled={!editable}
              onChange={(selectedOptions) =>
                setFormData({ ...formData, JOBFAM: selectedOptions ? selectedOptions.map((option) => option.value) : [] })
              }
              onMenuOpen={() => setOptionsFromCategory('jobfamilies', setOptions)}
            />
          </div>
          <div className="flex flex-1 flex-col">
            <div className="flex items-center justify-between mb-2">
              <label className="font-medium" htmlFor="jobroles">Relevant Job Roles:</label>
              {editable && (<AddNewButton category="jobroles" onSuccess={handleJobRoleSuccess} />)}
            </div>
            <Select
              inputId="jobroles"
              isMulti
              name="jobroles"
              options={options.jobroles}
              className="basic-multi-select"
              classNamePrefix="select"
              isSearchable
              placeholder="Select job roles.."
              value={options.jobroles.filter((option) => formData.JOB_ROLES.includes(option.value))}
              isDisabled={!editable}
              onChange={(selectedOptions) =>
                setFormData({ ...formData, JOB_ROLES: selectedOptions ? selectedOptions.map((option) => option.value) : [] })
              }
              onMenuOpen={() => setOptionsFromCategory('jobroles', setOptions)}
            />
          </div>
        </div>
      </form>
    </div>
  );
}

export default FunctionalAreaForm;