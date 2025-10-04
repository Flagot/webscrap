from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import math
import re
import time

driver = webdriver.Chrome(executable_path='C:/Users/love/Desktop/portifolio projects/webscrap/chromedriver.exe')
driver.implicitly_wait(10)
driver.maximize_window()
data = driver.get('https://www.linkedin.com/')

job_button = driver.find_element(By.XPATH, '/html/body/nav/ul/li[4]/a/span')
job_button.click()


def linkdin_data(job_title,country):

    title = driver.find_element(By.XPATH, '//*[@id="job-search-bar-keywords"]')
    location = driver.find_element(By.XPATH, '//*[@id="job-search-bar-location"]')
    title.clear()
    title.send_keys(job_title)
    location.clear()
    location.send_keys(country)

    search = driver.find_element(By.XPATH, '//*[@id="jobs-search-panel"]/form/button')
    search.click()
    x = 1
    while x < 100:
        driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
        time.sleep(1)
        x += 1
        try:
            button = driver.find_element(By.XPATH, "/html/body/div[1]/div/main/section[2]/button")
            driver.execute_script("arguments[0].click();", button)
        except:
            pass
    post_date_new = driver.find_elements(By.CLASS_NAME, "job-search-card__listdate--new")
    post_date = driver.find_elements(By.CLASS_NAME, "job-search-card__listdate")
    recruiting = driver.find_elements(By.CLASS_NAME, 'result-benefits__text')

    criteria_list,actively_hiring,no_of_applicant_list,numeric_value,job_this_month,job_this_week,Entry_level,internship,mid_senior,contract,ful_time,part_time = [],[],[],[],[],[],[],[],[],[],[],[]
    detail = driver.find_elements(By.CLASS_NAME, 'base-card__full-link')


    y = 0
    while y < len(detail):
        detail[y].click()
        y += 1
        time.sleep(2)
        # seemore = driver.find_element(By.XPATH,'/html/body/div[1]/div/section/div[2]/div/section[1]/div/div/section/button[1]')
        # seemore.click()
        try:
            applicants = driver.find_element(By.CLASS_NAME,'num-applicants__caption').text
            no_of_applicant_list.append(applicants)
            criteria = driver.find_element(By.CLASS_NAME,'description__job-criteria-list').text
            criteria_list.append(criteria)
           # description = driver.find_element(By.XPATH, '/html/body/div[1]/div/section/div[2]').text
           # print(description)
        except:
            pass



    for applicant in no_of_applicant_list:
        number = re.findall('\d+', applicant)
        for i in number:
            num = int(i)
            numeric_value.append(num)

    for i in recruiting:
        if i.text == 'Actively Hiring':
            actively_hiring.append(i)

    for i in range (len(post_date_new)):
        job_this_month.append(post_date_new[i])

    for i in range(len(post_date)):
        if 'month' not in post_date[i].text:
            job_this_month.append(post_date[i])
            if 'week' not in post_date[i].text:
                job_this_week.append(post_date[i])
    for each_criteria in criteria_list:
        one_item = each_criteria.split()
        for i in one_item:
            if i == 'Entry':
                Entry_level.append(i)
            elif i == 'Contract':
                contract.append(i)
            elif i == 'Full-time':
                ful_time.append(i)
            elif i == 'Part-time':
                part_time.append(i)
            elif i == 'Internship':
                internship.append(i)
            elif i == 'Mid-Senior':
                mid_senior.append(i)


    total_new_jobs = len(post_date_new)
    total_job = len(post_date) + len(post_date_new)
    total_job_this_month = len(job_this_month)
    total_jb_this_week = len(job_this_week)
    actively_hiring_number = len(actively_hiring)
    averge_applicant = math.fsum(numeric_value) // len(numeric_value)
    entry_job = len(Entry_level) / total_job *100
    internship_job =  len(internship) / total_job *100
    mid_senoir_job =  len(mid_senior) / total_job *100
    part_time_job =  len(part_time) / total_job *100
    full_time_job =  len(ful_time) / total_job *100
    contrat_job =  len(contract) / total_job *100

    # print(actively_hiring_number,total_job,total_jb_this_week,total_job_this_month,averge_applicant,entry_job,internship_job,mid_senoir_job,part_time_job,full_time_job,contrat_job)

    with open(f'linkedindata.txt', 'a') as f:
            f.write(f''' A summery of job posts on linkedin on qa automation in {country} \n
            The number of jobs posted on linkedin on QA Automation in {country} is: {total_job} \n
            The number of jobs posted on linkedin on QA Automation in {country} this month only is: {total_job_this_month} \n
            The number of jobs posted on linkedin on QA Automation in {country} this week only is: {total_jb_this_week} \n
            The number of jobs posted on linkedin on QA Automation in {country} which are actively hiring is : {actively_hiring_number} \n
            The number of average applicants for each job is {averge_applicant}\n
            The percentage of Entery level jobs is {entry_job}%\n
            The percentage of internships  is {internship_job}%\n
            The percentage of mid senoir level jobs is {mid_senoir_job}%\n
            The percentage of full time jobs is {full_time_job}%\n
            The percentage of part time  jobs is {part_time_job}%\n
            The percentage of contrat jobs is {contrat_job}%\n''')


country_list =['united states','united kingdom','india']
job_title_one = 'QA automation'
for i in country_list:
    linkdin_data(job_title_one,i)

# linkdin_data('qa automation','united states')


