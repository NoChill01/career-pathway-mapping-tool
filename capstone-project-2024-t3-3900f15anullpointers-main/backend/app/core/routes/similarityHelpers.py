from copy import copy
import spacy
import schemas
import numpy as np

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity
from nltk.stem import WordNetLemmatizer

from nltk.tokenize import word_tokenize
from nltk.corpus import stopwords
from nltk import download
from scipy.spatial.distance import cosine

import ssl
import certifi
ssl._create_default_https_context = ssl._create_unverified_context

# Load spaCy model
nlp_md = spacy.load('en_core_web_md')
nlp_lg = spacy.load('en_core_web_lg')

# Download NLTK data
download('punkt')
download('stopwords')
download('punkt_tab')
download('wordnet')

# defining the weight vectors for different similarity models
job_weights = {
    "Job_Title": 15,
    "Sectors": 7.5,
    "Sub_Sectors": 7.5,
    "Job_Family": 5,
    "Functional_Areas": 5,
    "Keywords": 15,
    "Job_Type": 0,
    "Demand_Status": 0,
    "Job_Description": 25,
    "Skills_And_Competencies": 7.5,
    "Related_Technologies_And_Tools": 7.5,
    "Potential_Transition_Roles": 0,
    "Potential_Transition_Roles_LINK": 0,
    "Reskilling_Upskilling": 5
}


def getJobWeights():
    return job_weights


sector_weights = {
    "Name": 80,
    "Description": 10,
    "Related_Job_Roles": 5,
    "Related_Sub_Sectors": 5
}


def getSectorWeights():
    return sector_weights


subsector_weights = {
    "Name": 80,
    "Description": 10,
    "Related_Job_Roles": 5,
    "Related_Sectors": 5
}


def getSubsectorWeights():
    return subsector_weights


family_weights = {
    "Name": 80,
    "Description": 10,
    "Related_Functional_Areas": 5,
    "Related_Job_Roles": 5
}


def getFamilyWeights():
    return family_weights


functional_area_weights = {
    "Name": 80,
    "Description": 10,
    "Related_Job_Families": 5,
    "Related_Job_Roles": 5
}


def getFunctionalAreaWeights():
    return functional_area_weights


model_weights = {
    'spacy': 0.8,
    'sklearn': 0.1,
    'nltk': 0.1
}


def check_sum(weight_vector):
    sum = 0.0
    for key in weight_vector:
        sum += weight_vector[key]
    return sum


def getSkip(str):
    skipObjects = [None, "nan", "", " ", "null", "na", "N/A", "N/a"]
    return str in skipObjects or len(str) == 0

# calculate the similarity between two objects based on their attributes and the weight vector
def get_similarity(obj1, obj2, weight_vector):
    factors = []
    for attribute in weight_vector:
        if (getSkip(obj1[attribute]) or getSkip(obj2[attribute])):
            continue
        to_compare_1 = lemmantized_string(cleaned_string(obj1[attribute]))
        to_compare_2 = lemmantized_string(cleaned_string(obj2[attribute]))
        if (getSkip(to_compare_1) or getSkip(to_compare_2)):
            continue
        
        # calculate the similarity using different models
        spacy_component = spacy_lg_similarity(to_compare_1, to_compare_2)
        sklearn_component = sklearnSimilarity(
            to_compare_1, to_compare_2)[0][1]
        nltk_component = nltk_similarity(to_compare_1, to_compare_2)
        similarity_components = {'spacy': spacy_component,
                                 'sklearn': sklearn_component,
                                 'nltk': nltk_component}
        sim_score = 0.0
        for component in similarity_components:
            sim_score += similarity_components[component] * \
                model_weights[component]
        sim_score *= float(weight_vector[attribute]) / 100.0
        factors.append(sim_score)

    scale = 2
    score = np.sum(factors) ** scale
    return {"similarity": score}

# calculates similarity using spaCy's medium model
def spacy_md_similarity(text1: str, text2: str):
    doc1 = nlp_md(text1)
    doc2 = nlp_md(text2)
    return doc1.similarity(doc2)

# calculates similarity using spaCy's large model
def spacy_lg_similarity(text1: str, text2: str):
    doc1 = nlp_lg(text1)
    doc2 = nlp_lg(text2)
    return doc1.similarity(doc2)

# calculates similarity using sklearn's cosine similarity
def sklearnSimilarity(text1: str, text2: str):
    # Convert the texts into TF-IDF vectors
    vectorizer = TfidfVectorizer()
    vectors = vectorizer.fit_transform([text1, text2])

    # Calculate the cosine similarity between the vectors
    similarity = cosine_similarity(vectors)
    return similarity

# calculates similarity using nltk's cosine similarity
def nltk_similarity(text1: str, text2: str):
    # Tokenize the job descriptions
    tokens1 = word_tokenize(text1)
    tokens2 = word_tokenize(text2)

    # Convert tokens to vectors (for simplicity, using word frequency)
    vector1 = {word: tokens1.count(word) for word in tokens1}
    vector2 = {word: tokens2.count(word) for word in tokens2}

    # Create a union of the words
    all_words = set(vector1.keys()).union(set(vector2.keys()))

    # Create vectors for cosine similarity
    vec1 = [vector1.get(word, 0) for word in all_words]
    vec2 = [vector2.get(word, 0) for word in all_words]

    # Calculate cosine similarity
    similarity = 1 - cosine(vec1, vec2)

    return similarity

# remove unwanted items from a list
def remove_items(test_list, items):

    # using filter() + __ne__ to perform the task
    res = copy(test_list)
    for item in items:
        res = list(filter((item).__ne__, res))

    return res

# clean the string by removing stopwords and special characters
def cleaned_string(text: str):
    tokens = word_tokenize(text)

    # Remove stopwords
    stop_words = set(stopwords.words('english'))
    tokens = [word for word in tokens if word.lower() not in stop_words]
    clean = remove_items(
        tokens, ['|', '.', '(', ')', ':', ';', '!', '?', '>', '<',])
    str = ' '.join(clean)
    return str

# lemmantize the cleaned text
def lemmantized_string(text: str):
    # Tokenize the text
    tokens = word_tokenize(text)

    # Lemmatize the tokens
    lemmatizer = WordNetLemmatizer()
    tokens = [lemmatizer.lemmatize(word) for word in tokens]
    # Join tokens back into a single string
    return ' '.join(tokens)
