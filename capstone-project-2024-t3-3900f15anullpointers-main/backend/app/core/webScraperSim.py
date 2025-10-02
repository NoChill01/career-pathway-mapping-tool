from fastapi import HTTPException
import requests
from bs4 import BeautifulSoup
from sqlalchemy import select
from sqlalchemy.orm import Session
import models
import spacy
import numpy as np
from nltk.stem import WordNetLemmatizer
from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from scipy.spatial.distance import cosine
import ssl
import certifi
import nltk
from db import get_session, get_engine
from sqlalchemy.sql import text
import schemas
import json
import utlis

# Set the default SSL context to an unverified context to avoid SSL certificate verification issues
ssl._create_default_https_context = ssl._create_unverified_context

# Download the required nltk resources
nltk.download('punkt')
nltk.download('stopwords')
nltk.download('wordnet')
nltk.download('omw-1.4')

# Load the spaCy model
nlp = spacy.load('en_core_web_md')

# Initialize the WordNet lemmatizer and the set of stopwords
lemmatizer = WordNetLemmatizer()
stop_words = set(stopwords.words('english'))

# Preprocess the text by tokenizing, lemmatizing, and removing stopwords
def preprocess_text(text):
    tokens = word_tokenize(text.lower())
    tokens = [lemmatizer.lemmatize(
        word) for word in tokens if word.isalpha() and word not in stop_words]
    return tokens

# Get the vector representation of a phrase by averaging the vectors of its constituent words
def get_phrase_vector(phrase, model):
    tokens = preprocess_text(phrase)
    vectors = [model(word).vector for word in tokens if model(word).has_vector]
    if not vectors:
        return np.zeros(model.vocab.vectors.shape[1])
    return np.mean(vectors, axis=0)

# Find a similar phrase in the text based on cosine similarity
def find_similar_phrase(target_phrase, text, threshold=0.7):
    processed_text = preprocess_text(text)
    target_vector = get_phrase_vector(target_phrase, nlp)

    if target_phrase.lower() in text.lower():
        return True

    phrase_length = len(preprocess_text(target_phrase))

    for i in range(len(processed_text) - phrase_length + 1):
        candidate_phrase = ' '.join(processed_text[i:i + phrase_length])
        candidate_vector = get_phrase_vector(candidate_phrase, nlp)

        if np.linalg.norm(candidate_vector) != 0:
            similarity = 1 - cosine(target_vector, candidate_vector)
            if similarity >= threshold:
                return True

    return False

# Scrape the job details from the job URL
def scrape_job_details(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/85.0.4183.121 Safari/537.36"
    }
    response = requests.get(url, headers=headers)

    soup = BeautifulSoup(response.content, 'html.parser')

    return soup

# Extract the job details from the HTML content
def extract_job_details(html_content, job_url):
    soup = html_content

    title_tag = soup.find('h1')
    job_title = title_tag.get_text().strip() if title_tag else 'Not Found'

    description = soup.find('div', class_='field--type-text-with-summary')
    job_description = description.get_text(
        strip=True) if description else 'N/A'

    return {
        'Job Title': job_title,
        'Job Summary': job_description,
        'link': job_url
    }

# Extract the job links from the URL
def extract_url(url):
    response = requests.get(url)
    html_content = response.content

    soup = BeautifulSoup(html_content, 'html.parser')

    job_links = []
    for link in soup.find_all('a', href=True):
        href = link['href']

        if '/job/' in href:
            full_url = href if href.startswith('http') else url + href
            job_links.append(full_url)
            unique_list = list(set(job_links))

    return unique_list

# Scrape the job links based on the base URL and the number of pages
def scrape_job_links(base_url, num_pages=1):
    all_job_links = []
    for page in range(1, num_pages + 1):
        page_url = f"{base_url}?page={page-1}"
        print(f"Scraping page {page}: {page_url}")
        job_links = extract_url(page_url)
        all_job_links.extend(job_links)

        if not job_links:
            break

    return all_job_links

# Main function to scrape from the URL and extract the job details
def html_scrape(url, num_pages):
    trial = scrape_job_links(url, num_pages=num_pages)
    total = []

    x = 0
    for job_url in trial:
        job_data = scrape_job_details(job_url)
        final = extract_job_details(job_data, job_url)
        total.append(final)
        x += 1
        # Uncomment the below code to run the full webscraper
        if x >= 3:
            break

    return total

################################################################################
# List of job attributes to categorize the job data

# Sample defined list of job attributes
# Commented these out for the actual web scraper to run
skills = ['Adaptability']
job_families = ['Public Education']
sectors = ['Built Environment']
sub_sectors = ['Automation and Robotics']
functional_areas = ['Project Management']

# Replace the hardcoded lists with the below code to get the actual data from the database
# skills = get_items(models.SKILL.SKILL_NAME)
# job_families = get_items(models.JOBFAMILY.JOB_FAM_NAME)
# sectors = get_items(models.SECTOR.SECTOR_NAME)
# sub_sectors = get_items(models.SUBSECTOR.SUBSECTOR_NAME)
# functional_areas = get_items(models.FUNCTIONALAREA.JOB_FUNC_AREA_NAME)

################################################################################

# Get the list of categories from the database
def get_items(column):
    session = get_session()
    try:
        # Create the select statement
        statement = select(column)

        # Execute the query
        results = session.execute(statement).scalars().all()
        return results
    except Exception as e:
        session.rollback()
        raise HTTPException(400, f"Error in getting items: {e}")
    finally:
        session.close()



# Process job data and add keywords if similar phrases are found
def categorize_job_data_with_similarity(job_info, skill_list, job_family_list, sector_list, sub_sector_list, functional_area_list, threshold):
    print("running similarities")
    job_data_with_keywords = []
    for job in job_info:
        job_summary_text = " ".join(job['Job Summary'].split())

        job_with_keywords = {
            'JOB_TITLE': job['Job Title'],
            'JOB_DESC': job['link'],
            'SKILLS': [skill for skill in skill_list if find_similar_phrase(skill, job_summary_text, threshold)],
            'FAMILIES': [jf for jf in job_family_list if find_similar_phrase(jf, job_summary_text, threshold)],
            'SECTORS': [sector for sector in sector_list if find_similar_phrase(sector, job_summary_text, threshold)],
            'SUBSECTORS': [sub_sec for sub_sec in sub_sector_list if find_similar_phrase(sub_sec, job_summary_text, threshold)],
            'FUNCTIONAL_AREAS': [fa for fa in functional_area_list if find_similar_phrase(fa, job_summary_text, threshold)],
            'JOB_KEYWORDS': "_Unassigned_",
            'JOB_TYPE': "Existing",
            'JOB_DEMAND': "Unassigned",
            'RELATED_TECH_TOOLS': '_Unassigned_',
            'POTENTIAL_TRANSITION_ROLES': '_Unassigned_',
            'POTENTIAL_TRANSITION_JOBS': [],
            'REQUIRED_RESKILL_UPSKILL': "_Unassigned_",
            'APPROVAL_STATUS': 0

        }

        print(json.dumps(job_with_keywords))
        print(type(json.dumps(job_with_keywords)))

        job_data_with_keywords.append(json.dumps(job_with_keywords))

    return job_data_with_keywords

# Main function to scrape the job data and categorize it based on similarity
def web_scraper(url='https://www.energyjobline.com/jobs', num_pages=1, threshold=0.7):
    print(num_pages, threshold)
    Job_Info = html_scrape(url, num_pages)
    job_data_with_keywords = categorize_job_data_with_similarity(
        Job_Info, skills, job_families, sectors, sub_sectors, functional_areas, threshold)

    return job_data_with_keywords
