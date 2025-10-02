import React, { useEffect, useState } from 'react';
import Cookies from 'js-cookie';
import DataGrid from './components/DataGrid';
import Navi from './components/Navi';
import LoginSideBar from './components/LoginSideBar';
import CategorySideBar from './components/CategorySideBar';
import AdminToolDashboard from './components/AdminToolDashboard';
import './stylesheets/Tailwind.css';
import AdminToolElement from './components/AdminToolElement';
import image_ATB from './resources/AdminToolButton.png';
import AddForm from './components/AddForm'
import { handleDataRetrieve } from './routes';
import columnModel from './utils/columnModel';
import dataStrip from './utils/dataStrip';
import { setPreferredColorScheme, updateDarkModebyCookie } from './utils/metaUtils';
import { handleDownload, useFileUpload } from './routes/handleCSV';
import handleCheckWebScrape from './routes/handleCheckWebScrape';
import { ToastContainer, toast } from 'react-toastify';
import 'react-toastify/dist/ReactToastify.css';
import { AgGridReact } from 'ag-grid-react';
import { getSelectedRow } from './utils/getSelectedRow';
import handleMultiRowDelete from './routes/handleMultiRowDelete';


const App: React.FC = () => {
  // Dark mode update
  const [isDarkMode, setIsDarkMode] = useState(false);

  useEffect(() => {
    updateDarkModebyCookie(setIsDarkMode);
    setPreferredColorScheme(isDarkMode);
  }, [isDarkMode]);

  // URL Path update
  const [currentPath, setCurrentPath] = useState<string>(window.location.pathname);
  useEffect(() =>{
    const handlePathChange = () => {
      setCurrentPath(window.location.pathname);
      window.location.reload();
    }

    window.addEventListener('popstate', handlePathChange);
    return () => {
      window.removeEventListener('popstate', handlePathChange);
    }
  }, [currentPath]);

  // Cookie handling for notifications
  useEffect(() => {
    const webScrape = Cookies.get('webScrape');
    if (webScrape) {
      handleCheckWebScrape(webScrape);
    }

    const validCredentials = Cookies.get('validCredentials');
    if (validCredentials === 'true') {
      toast.success('Login Successful');
      setTimeout(() => {
        Cookies.remove('validCredentials');
      }, 1000);
    }

    const successLogout = Cookies.get('successLogout');
    if (successLogout === 'true') {
      toast.success('Logout Successful');
      setTimeout(() => {
        Cookies.remove('successLogout');
      }, 1000);
    }

    const validPost = Cookies.get('postRequest');
    if (validPost === 'true') {
      toast.success('Add Queued Successfully');
      setTimeout(() => {
        Cookies.remove('postRequest');
      }, 1000);
    }

    const validPut = Cookies.get('putRequest');
    if (validPut === 'true') {
      toast.success('Update Queued Successfully');
      setTimeout(() => {
        Cookies.remove('putRequest');
      }, 1000);
    }

    const validDelete = Cookies.get('deleteRequest');
    if (validDelete === 'true') {
      toast.success('Delete Queued Successfully');
      setTimeout(() => {
        Cookies.remove('deleteRequest');
      }, 1000);
    }

    const validMultiDelete = Cookies.get('validMultiDelete');
    if (validMultiDelete) {
      toast.success(`${validMultiDelete} row(s) deleted successfully`);
      setTimeout(() => {
        Cookies.remove('validMultiDelete');
      }, 1000);
    }
  }, []);

  // State variables for components logic
  const [isLoginSideBarOpen, setIsLoginSideBarOpen] = React.useState<boolean>(false);
  const [isCategorySideBarOpen, setIsCategorySideBarOpen] = React.useState<boolean>(false);
  const [isAdminToolButtonOpen, setIsAdminToolButtonOpen] = React.useState<boolean>(true);
  const [isAdminToolDashboardOpen, setIsAdminToolDashboardOpen] = React.useState<boolean>(false);
  const [isAddOpen, setIsAddOpen] = React.useState<boolean>(false);
  const [isMultiRowSelectOption, setIsMultiRowSelectOption] = React.useState<boolean>(false);

  // Variables for category table being displayed
  const [selectedCategory, setSelectedCategory] = React.useState<string>('jobroles');
  const [rowData, setRowData] = useState<any[]>([]);
  const [columnDefs, setColumnDefs] = useState<any[]>([]);
  const [isLoading, setIsLoading] = useState<boolean>(true);

  // Variables for the Pop-up forms
  const [formType, setFormType] = React.useState<string>('view');
  const [id, setId] = React.useState<string | undefined>(undefined);

  // Refs for the components on the page
  const refs = {
    loginSidebarRef: React.useRef<HTMLDivElement>(null),
    categorySideBarRef: React.useRef<HTMLDivElement>(null),
    loginButtonRef: React.useRef<HTMLDivElement>(null),
    hamburgerMenuRef: React.useRef<HTMLDivElement>(null),
    AdminToolDashboardRef: React.useRef<HTMLDivElement>(null),
    DataGridRef: React.useRef<AgGridReact>(null),
  };

  const handleAdminLoginClick = () => {
    setIsLoginSideBarOpen(!isLoginSideBarOpen);
  };

  const handleCategorySideBarClick = () => {
    setIsCategorySideBarOpen(!isCategorySideBarOpen);
  };

  const handleAdminToolButtonClick = () => {
    setIsAdminToolButtonOpen(false);
    setIsAdminToolDashboardOpen(true);
  };

  const handleReturnButtonClick = () => {
    setIsAdminToolDashboardOpen(false);
    setIsAdminToolButtonOpen(true);
  };

  const handleAddButtonClick = () => {
    setIsAddOpen(true);
    setFormType('add');
  };

  /**
   * Function to handle the click event of the delete button
   * execute the mutirow delete function if the user has selected the rows
   */
  const handleDeleteButtonClick = async () => {
    if (!isMultiRowSelectOption) {
      toast.info("Select the row(s) you want to delete and click the delete button again");
      setIsMultiRowSelectOption(true);
    } else {
      try {
        const selectedIds = getSelectedRow(refs.DataGridRef);
        toast.warning("Start processing multiple row deletion...");
        await handleMultiRowDelete(selectedCategory, selectedIds);
        Cookies.set("validMultiDelete", selectedIds.length.toString());
        setTimeout(() => {
          window.location.reload();
        }, 3000);
      } catch (error: any) {
        toast.error(error.message);
      }
      setIsMultiRowSelectOption(false);
    }
  }

  /**
   * Function to handle the click event of the auto scrape button
   * set the form type to add and selected category to webscrape
   * open the add form
   */
  const handleWebScrapeButtonClick = () => {
    setSelectedCategory('webscrape');
    setFormType('add');
    setIsAddOpen(true);
  }

  /**
   * Function to handle the click event of the expanded view button
   * set the form type to view or approve based on the selected category
   */
  const handleExpandedViewClick = (id: string) => {
    // check the selected category again on url parameter
    const urlParams = new URLSearchParams(window.location.search);
    const selectedCategory = urlParams.get('category');
    if (selectedCategory === 'pendings') {
      setFormType('approve');
    } else {
      setFormType('view');
    }
    setId(id);
    setIsAddOpen(true);
  }

  const adminSessionToken = Cookies.get("adminSessionToken");

  const uploadHandlers = useFileUpload(selectedCategory);


  // get the selected category from the url parameter
  useEffect(() => {
    const urlParams = new URLSearchParams(window.location.search);
    // function to fetch data based on category
    const fetchData = async (category: string) => {
      try {
        setIsLoading(true);
        let data = await handleDataRetrieve(category)
        data = dataStrip(data);
        setRowData(data);
        setColumnDefs(columnModel(category, handleExpandedViewClick));
        setIsLoading(false);
      } catch (error) {
        console.error(`Couldnt catch data for ${selectedCategory}:`, error);
        setIsLoading(false);
      }
    };

    const category = urlParams.get('category');
    if (category) {
      setSelectedCategory(category);
      fetchData(category);
    } else {
      // set url parameter to default category
      window.history.pushState({}, "", "?category=jobroles");
    }
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, []);

  return (
    <div className="h-screen">
      <div className="h-[10%]">
        <Navi
          onAdminLoginClick={handleAdminLoginClick}
          onCategorySideBarClick={handleCategorySideBarClick}
          loginButtonRef={refs.loginButtonRef}
          hamburgerMenuRef={refs.hamburgerMenuRef}
          sessionToken={adminSessionToken}
          category={selectedCategory}
          isDarkMode={isDarkMode}
          setIsDarkMode={setIsDarkMode}
        />
      </div>
      <AddForm onClose={() => setIsAddOpen(false)} show={isAddOpen} selectedCategory={selectedCategory} formType={formType} viewId={id} />
      <div className='relative flex flex-col items-center justify-center h-[90%] bg-bgGray text-white p-10 overflow-x-hidden'>
        {/* Loading bar in case loading in the table takes too long */}
        {isLoading ? (
          <p>Loading data...</p>
        ) : (
          <DataGrid
            gridRef={refs.DataGridRef}          
            rowData={rowData}
            columnDefs={columnDefs}
            category={selectedCategory}
            isDarkMode={isDarkMode}
            isMultipleRowSelection={isMultiRowSelectOption}
          />
        )}

        <div
          className={`absolute h-full top-0 right-0 z-10 w-full sm:w-1/3 xl:w-1/4 transition-transform duration-300 ${isLoginSideBarOpen ? "translate-x-0" : "translate-x-full"
            }`}
          ref={refs.loginSidebarRef}
        >
          <LoginSideBar
            exceptions={[refs.loginButtonRef]}
            onClose={() => setIsLoginSideBarOpen(false)}
          />
        </div>

        <div
          className={`absolute h-full top-0 left-0 z-10 w-full sm:w-1/3 xl:w-1/4 transition-transform duration-300 ${isCategorySideBarOpen ? "translate-x-0" : "-translate-x-full"
            }`}
          ref={refs.categorySideBarRef}
        >
          <CategorySideBar
            exceptions={[refs.hamburgerMenuRef]}
            onClose={() => setIsCategorySideBarOpen(false)}
          />
        </div>

        {adminSessionToken && (
          <div>
            <div
              className={`absolute bottom-4 right-2 md:bottom-14 md:right-10 m-5 z-1 opacity-85 hover:opacity-100 ${!isAdminToolButtonOpen ? "hidden" : ""
                }`}
            >
              <AdminToolElement
                onClick={handleAdminToolButtonClick}
                image_ATB={image_ATB}
                image_ATB_alt=""
              />
            </div>
            <div
              className={`absolute bottom-5 right-0 md:bottom-10 md:right-10 transitiion-transform duration-300 origin-bottom-right ${isAdminToolDashboardOpen ? "scale-full" : "scale-0"
                }`}
              ref={refs.AdminToolDashboardRef}
            >
              <AdminToolDashboard
                onClose={() => {
                  setIsAdminToolDashboardOpen(false);
                  setIsAdminToolButtonOpen(true);
                }}
                handleReturnButtonClick={handleReturnButtonClick}
                handleAddButtonClick={handleAddButtonClick}
                handleAutoScrapeButtonClick={handleWebScrapeButtonClick}
                handleDownloadButtonClick={() => handleDownload(selectedCategory)}
                handleUploadButtonClick={uploadHandlers}
                handleDeleteButtonClick={handleDeleteButtonClick}
                exceptions={[refs.AdminToolDashboardRef]}
                selectedCategory={selectedCategory}
              />
            </div>
          </div>
        )}
      </div>
      <ToastContainer
        position="bottom-right"
        autoClose={3000}
        hideProgressBar={false}
        newestOnTop={false}
        closeOnClick
        rtl={false}
        pauseOnFocusLoss
        pauseOnHover={false}
        draggable
        theme="light"
      />
    </div>
  );
};

export default App;
