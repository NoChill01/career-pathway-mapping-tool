// set the url parameter to the selected category
const handleCategoryParams = (category: string) => {
    window.history.pushState({}, '', `?category=${category}`);
    window.location.reload();
}

export default handleCategoryParams;