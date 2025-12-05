import os
from linkedin_scraper import Person, actions
from selenium import webdriver
from selenium.webdriver.chrome.service import Service
driver = webdriver.Chrome(service=Service(r"D:\linkedin_scraper\chromedriver.exe"))

email = os.getenv("LINKEDIN_USER")
password = os.getenv("LINKEDIN_PASSWORD")
actions.login(driver, email, password) # if email and password isnt given, it'll prompt in terminal
person = Person("https://www.linkedin.com/in/ali-hassan-khaliq-767150318/", driver=driver)

# Print scraped profile details
print(person)
print("Experiences:")
for exp in getattr(person, 'experiences', []):
	print(exp)
print("Educations:")
for edu in getattr(person, 'educations', []):
	print(edu)

