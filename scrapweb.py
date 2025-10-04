from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import time


driver = webdriver.Chrome(executable_path ='C:/Users/love/Desktop/portifolio projects/webscrap/chromedriver.exe')
driver.maximize_window()
time.sleep(3)
data = driver.get('https://www.linkedin.com/')

job_button =driver.find_element(By.XPATH,'/html/body/nav/ul/li[4]/a/span')
time.sleep(3)
job_button.click()

time.sleep(3)
title = driver.find_element(By.XPATH,'//*[@id="job-search-bar-keywords"]')
location = driver.find_element(By.XPATH,'//*[@id="job-search-bar-location"]')

title.send_keys("QA Automation")
location.clear()
location.send_keys("United States")

search =driver.find_element(By.XPATH,'//*[@id="jobs-search-panel"]/form/button')
time.sleep(3)
search.click()

x = 2
while x<10:
    driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
    x+=1
    try:
      button = driver.find_element(By.XPATH,'//*[@id="main-content"]/section/button')
      time.sleep(3)
      button.click()
    except:
        pass
        time.sleep(1)
# a code to open job details
# detail = driver.find_elements(By.CLASS_NAME, 'base-card__full-link')
# i = 0
# while i < len(detail):
#         detail[i].click()
#         # exp_level = driver.find_elements(By.CLASS_NAME,"description__job-criteria-text description__job-criteria-text--criteria")
#         # employment_type.append().driver.find_element(By.CLASS_NAME,"description__job-criteria-text description__job-criteria-text--criteria")[0].text
#         # number_of_applicants.append().driver.find_element(By.CLASS_NAME, "num-applicants__caption")[0].text
#         i += 1

each_job_detail = driver.find_elements(By.CLASS_NAME,'base-search-card__info')
recruiting = driver.find_elements(By.CLASS_NAME,"job-flavors__label t-12 t-black--light")
post_date = driver.find_elements(By.CLASS_NAME,"job-search-card__listdate--new")
post_date_sec = driver.find_elements(By.CLASS_NAME,"job-search-card__listdate")
job_this_month = []
for i in range (len(post_date)):
    job_this_month.append(post_date[i])
for i in range(len(post_date_sec)):
    if 'month' not in post_date_sec[i].text:
        job_this_month.append(post_date_sec[i])
total_job = len(post_date) + len(post_date_sec)
total_job_this_month = len(job_this_month)

with open(f'data.txt', 'w') as f:
    f.write(f'''The number of jobs posted on linkedin on QA Automation in united States is: {total_job}
    The number of jobs posted on linkedin on QA Automation in united States this month only is: {total_job_this_month}
    The number of jobs still actively recruiting is : {len(recruiting)}\n''')
    f.write(f'Job Details\n')
    i = 0
    while i < len(each_job_detail):
        f.write(f'{each_job_detail[i].text}\n')
        i+=1

# print(f'''The number of jobs posted on linkedin on QA Automation in united States is: {total_job}
# The number of jobs posted on linkedin on QA Automation in united States this month only is: {total_job_this_month}
# The number of jobs still actively recruiting is : {len(recruiting)}''')
