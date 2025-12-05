# CIS580 HW 3: Bug Localization
# University of Michigan Dearborn
# Erika Valle-Baird

# Task 1: Preprocessing
# Bug Reports: 
# Clean and tokenize the text (summary + description). 
# Remove Stopwords
# Apply stemming
# Source Code Files: Extract tokens and/or comments. 

# Task 2: TF-IDF Vectorization
# Represent each Bug Report and each Source Code File as a TF-IDF vector using a library like scikit-learn or any other library.

# Task 3: Cosine Similarity & Ranking
# For each bug report:
# Compute Cosine Similarity between its TF-IDF Vector and each Source File’s Vector.
# Rank all source files by Similarity Score (descending).

# Task 4: Ground Truth File & CSV Output
# For each bug report:
# For each ground-truth file, record its rank in your similarity-ordered file list (rank 1 = highest similarity).
# If a bug report has multiple ground-truth fix files, record the rank of the best one.


# Necessary Libraries to Run the COde
import nltk  
import magic
import string
from nltk.corpus import stopwords
from nltk.stem import PorterStemmer
from sklearn.feature_extraction.text import TfidfVectorizer
from math import log
import numpy as np
import pandas as pd
from nltk.tokenize import word_tokenize
import re
import tokenize
import os
import javalang
import io
from comment_parser import comment_parser
from javalang.tokenizer import JavaTokenizer
import csv
from pathlib import Path
from sklearn.metrics.pairwise import cosine_similarity

# Download the punkt Tokenizer Models
try:
    nltk.data.find('tokenizers/punkt')
except nltk.downloader.DownloadError:
    nltk.download('punkt')

# Create Lists to hold the summary and description
#summary_list = list()
#description_list = list()
# Instead the other lists can just contain this data as an item w/in it
#stem_list = []

# Clean the text (summary + description). 
#def cleanText(text):
# Lowercase Words
 #   text = text.lower()
# Remove Punctuation
 #   text = re.sub(f"[{re.escape(string.punctuation)}]", "", text)
 ##   text = re.sub(r'\d+', '', text)
# Remove Whitespace
 #   text = " ".join(text.split())
 #   return text

# Tokenize the text (summary + description). 
#def tokenizeList(text_list):
 #   tokenized_list = []
#    for text in text_list:
# Clean the Text
   #     cleaned_text = cleanText(text)  
# Tokenize the Words
  #      tokens = word_tokenize(cleaned_text)  
  #      tokenized_list.append(tokens)
  #  return tokenized_list

# Open the File to Remove Stop Words & Stemming
#with open(input_file, 'r') as f:
#	lines = f.read().splitlines()
#	for line in lines:
#		items = line.split("\t")
#		summary_list.append(items[2])
	#	description_list.append(items[3])
	# Clean and Tokenize the Text
#	summary_list = tokenizeList(summary_list)
#	description_list = tokenizeList(description_list)
	# Remove Stopwords
#	summary_list = removeStopWords(summary_list)
#	description_list = removeStopWords(description_list)
	# Apply Stemming
#	summary_list = stemList(summary_list)
#	description_list = stemList(description_list)

# Lets make sure these lists have the appropriate data before moving on
#print("Summary List: ", summary_list)
#print("Description List: ", description_list)

# Source Code
# Function to Search all Folders within the Directory and Check for .java Files and Returns a List of File Paths with the .java Ending
#def findJavaFiles(root_dir):
    # List to Hold the Tokenized Files
 #   tokenized_files = {}
    #java_files = []
    # List to Apply Stemming
 #   stemming = PorterStemmer()
 #   for dirpath, dirnames, filenames in os.walk(root_dir):
   #     for filename in filenames:
        #    if filename.endswith(".java"):
       #         full_path = os.path.join(dirpath, filename)
                #extractFromFile(full_path)
                #java_files.append(full_path)
    # trying with tokenizing the code during this process instead of calling other function
       #         try:
                 #     with open(full_path, 'r', encoding = 'utf-8') as f:
           #                 java_code = f.read()
                  #          tokens = list(javalang.tokenizer.tokenize(java_code))
                 #           tokenized_files[full_path] = tokens
                            # Adding Stemming
          #                  stem_tokens = [stemming.stem(token.lower()) for token in tokens if token.isalnum()]
              #              tokenized_files[full_path] = stem_tokens
            #    except Exception as e:
               #       print(f"Error processing {full_path}: {e}")
                
    #return java_files
    #return tokenized_files

#def extractFromFile(file_path):
     # with open(file_path, 'r', encoding='utf-8') as f:
        #    source_code = f.read()
        #    try:
                #  tokens = javalang.tokenizer.tokenize(source_code)
                #  for token in tokens:
                       # print(token)
            #except javalang.tokenizer.LexerError as e:
                  #print(f"Error tokenizing {file_path}: {e}")

# Path to the Folder Holding all the Subfolders that may Contain the .java Extension
#directory_to_search = "C:\\Users\\airik\\OneDrive\\Desktop\\HW3\\CIS580_Assignment_BugLocalization\\sourceFile_aspectj\\org.aspectj" 

#Below was code to ensure the files with the .java were successfully found within the directory
# Function Call to Iterate Through and Check Those Files
# Returns a List of all the Files Found
#found_java_files = findJavaFiles(directory_to_search)
# Print to Screen to Debug Since Had Issues Due to Needing \\ in Windows for File Path
#if found_java_files:
   # print("Found .java files:")
   # for file_path in found_java_files:
       # print(file_path)
#else:
   # print("No .java files found in the specified directory or its subfolders.")

# Tokenize the files-
#tokenized_code = findJavaFiles(directory_to_search)

# Let's print to screen to make sure tokenizing was successful
#for file_path, tokens in tokenized_code.items():
   #   print(f"Tokens for {file_path}:")
      #for token in tokens:
            # Removing the Print since goes on forever 
           #print(f" Type: {token.value}, Value: {token.value}")
            #continue
    #  print(f"Stemmed Tokens: {tokens[:20]}...")
   #   print("-" * 30)
      








# Redid Above to Utilize Functions that Either File Can Call Instead of Being so Specific
# Previous Code Had Been Too Intricate Already, Tried to Condense but Didn't Want to Completely Remove Old Code In Case I needed to Reference it Later

# Global Variable, Moved From Inside Specific Functions to Globally
porter_stemmer = PorterStemmer()

# Moved All Defined Variables Here to Better Keep Track of Them
# Create and Initialize Stop Words List
stop_word_list = ['i', 'me', 'my', 'myself', 'we', 'our', 'ours', 'ourselves', 'you', 'your', 'yours', 'yourself', 'yourselves', 'he', 'him', 'his', 'himself', 'she', 'her', 'hers', 'herself', 'it', 'its', 'itself', 'they', 'them', 'their', 'theirs', 'themselves', 'what', 'which', 'who', 'whom', 'this', 'that', 'these', 'those', 'am', 'is', 'are', 'was', 'were', 'be', 'been', 'being', 'have', 'has', 'had', 'having', 'do', 'does', 'did', 'doing', 'a', 'an', 'the', 'and', 'but', 'if', 'or', 'because', 'as', 'until', 'while', 'of', 'at', 'by', 'for', 'with', 'about', 'against', 'between', 'into', 'through', 'during', 'before', 'after', 'above', 'below', 'to', 'from', 'up', 'down', 'in', 'out', 'on', 'off', 'over', 'under', 'again', 'further', 'then', 'once', 'here', 'there', 'when', 'where', 'why', 'how', 'all', 'any', 'both', 'each', 'few', 'more', 'most', 'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same', 'so', 'than', 'too', 'very', 's', 't', 'can', 'will', 'just', 'don', 'should', 'now']


# Variable to Hold Bug Localization File
input_file = ".\CIS580_Assignment_BugLocalization\AspectJ_Dataset.txt"
# Variable to Hold Directory Location
# Replace with Location Where you Are Holding the Directory on Your Personal Computer
#directory_to_search = "C:\\Users\\airik\\OneDrive\\Desktop\\hw3\\CIS580_Assignment_BugLocalization\\sourceFile_aspectj\\org.aspectj"

# Changed this so it can just be held within the directory and you will not have to change it to your personal computer
directory_to_search = ".\CIS580_Assignment_BugLocalization\sourceFile_aspectj\org.aspectj"
x = 0

# Various Lists to Hold the Rankings, Bugs, Source Files, etc.
# File Paths
paths = list()
source_files = list()
bug_files = list()
# List to Hold the Data During iteration
data = list()
# Lists to Hold the Ranking, Bugs, and Tokenized Files
tokenized_files = list()
bug_list = list()
rank_list = list()
# TF-IDF Vectorization
tfidf = TfidfVectorizer()


# Functions to Remove Stop Words Task 1 in Both the Bug Reports and Source Files
# Remove Stop Words
def removeStopWords(my_list):
	removed_stop_words = list()
	for items in my_list:
		item = items
		for s_list in stop_word_list:
			item = items.replace(s_list, "")
		removed_stop_words.append(item)
	return removed_stop_words

# Function to Apply Stemming to Both the Bug Reports and Source Files
def stemList(my_list):
	stem_list = list()
	for split_words in my_list:
		stem_line = ""
		words = split_words.split(" ")
		stem_word = [porter_stemmer.stem(word) for word in words]
		for s_word in stem_word:
			stem_line = stem_line + " " + s_word
		stem_list.append(stem_line)
	return stem_list


# Function to Assist in Iterating Through the Directory for the Source Code Files
def iterateThroughDirectory(path='.'):
    for entry in os.listdir(path):
        full_path = os.path.join(path, entry)
        if os.path.isdir(full_path):
            iterateThroughDirectory(full_path)
        else:
            source_files.append(full_path)




# Open the Bug File, Iterate through the Lines and Update Lists With Specific File Contents 
with open(input_file, 'r') as f:
	lines = f.read().splitlines()
	headerFlag = True
	for l in lines:
		if(headerFlag != True):
			items = l.split("\t")
# Each Bug Report is Associate w/the Corresponding List Item- 0: ID, 1: Bug ID, 2: Summary, 3: Description, 4: Report Time, 5: Report Time Stamp, 6: Status, 7: Commit, 8: Commit Timestamp, 9: Files 
# 2: Summary, 3: Description
			data.append(items[2] + " " + items[3])
# 9: The Associated Files w/that Bug Report
			bug_files.append(items[9])
# 1 is the Bug ID
			bug_list.append(items[1])
		headerFlag = False

# For Bug REPORTS-
# Remove Stop Words from the Bug Reports
data = removeStopWords(data)
# Apply Stemming to the Bug Reports
data = stemList(data)
# Represent Each Bug Report as a TF-IDF Vector
# Code From: https://scikit-learn.org/stable/modules/generated/sklearn.feature_extraction.text.TfidfVectorizer.html
tfidfResult = tfidf.fit_transform(data)




# For Source Code Files-
# Iterate Through the Directory
iterateThroughDirectory(directory_to_search)

# Deal with Source Files
for file in source_files:
	end = str(file).split(" ")[1]
	# For Windows Users, Will Receive Error "SyntaxError: (unicode error) 'unicodeescape' codec can't decode bytes in position 2-3: truncated \UXXXXXXXX escape" without 
	# Adding an Extra \ for each \ Found in the File Path
	beginning = str(file).rsplit('\\', 1)[0]
	paths.append(beginning + "\\" + end)
	with open(file, 'r') as f:
		content = f.read()
		try:
			parse = comment_parser.extract_comments_from_str(content, 'text/x-java-source')
			for i in parse:
				tokenized_files.append(str(i))
# There was an error in the d43a391 decwStringsErroneous.java File, by Having it Print the Error File to Screen I was able to 
# Find and Correct the Missing Comment Ending Bracket to That was Needed to Read the aspect WarningAspect Function
		except Exception as e:
			print(f"Error Found During Parsing {file}: {e}")

# Remove Stop Words From Source Code Files
tokenized_files = removeStopWords(tokenized_files)
# Apply Stemming to Source Code Files
tokenized_files = stemList(tokenized_files)
# Transforming Source Code Files into TF-IDF Vector
tfidfFileResult = tfidf.transform(tokenized_files)
# Comput Cosine Similarity
# Code From: https://scikit-learn.org/stable/modules/generated/sklearn.metrics.pairwise.cosine_similarity.html
cosineOutput = cosine_similarity(tfidfResult, tfidfFileResult)



# Need to Rank the Bug ID List w/the Cooresponding Cosine Similarity 
for id in cosineOutput:
	rank_list.append([id[0], bug_list[x]])
	x = x + 1

# Assignment Calls for a Descending List Based on the BugID
sortedList = sorted(rank_list, reverse = True)

# Create the CSV File that Holds the BugID | Rank
# Code From: https://docs.python.org/3/library/csv.html
with open("bug_localization_ranks.csv", 'w', newline='') as f:
	fieldNames = ['BugID', 'Rank']
	writer = csv.DictWriter(f, fieldnames = fieldNames)
	writer.writeheader()
	for id in sortedList:
		writer.writerow({'BugID':id[1], 'Rank':id[0]})
