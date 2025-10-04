from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
import math
import re
import time

driver = webdriver.Chrome(executable_path='C:/Users/love/Desktop/portifolio projects/webscrap/chromedriver.exe')
driver.implicitly_wait(10)
driver.maximize_window()


def indeed_data(job_title,country):
    data = driver.get('https://www.indeed.com/worldwide?from=mobRdr&utm_source=%2Fm%2F&utm_medium=redir&utm_campaign=dt')
    united_states = driver.find_element(By.XPATH, '//*[@id="page"]/div/div/ul/li[59]/a')
    united_kingdom = driver.find_element(By.XPATH, '//*[@id="page"]/div/div/ul/li[58]/a/span')
    india = driver.find_element(By.XPATH, '//*[@id="page"]/div/div/ul/li[22]/a/span')

    if country == 'united states':
        driver.execute_script("arguments[0].click();", united_states)
        y=66
    if country == 'united kingdom':
        driver.execute_script("arguments[0].click();", united_kingdom)
        y=26
    if country == 'india':
        driver.execute_script("arguments[0].click();", india)
        y=60
    #
    title = driver.find_element(By.XPATH, '//*[@id="text-input-what"]')
    driver.execute_script("arguments[0].click();", title)
    title.send_keys(job_title)
    search = driver.find_element(By.XPATH, '//*[@id="jobsearch"]/button')
    driver.execute_script("arguments[0].click();", search)

    numeric_value,job_this_month,job_this_week,all_date,all_job_location,all_job_type,contract, ful_time, part_time,remote,hybrid,onsite =[], [],[],[],[],[],[],[],[],[],[],[]

    x = 1
    while x < y:
        driver.execute_script("window.scrollTo(0,document.body.scrollHeight)")
        if x == 1:
            data_attribute = f'#jobsearch-JapanPage > div > div > div.jobsearch-SerpMainContent > div.jobsearch-LeftPane > nav > div:nth-child(6) > a'
        else:
            data_attribute = f'#jobsearch-JapanPage > div > div > div.jobsearch-SerpMainContent > div.jobsearch-LeftPane > nav > div:nth-child(7) > a'
        try:
            post_date = driver.find_elements(By.CLASS_NAME, "date")
            job_type_location = driver.find_elements(By.CLASS_NAME, "companyLocation")
            job_type = driver.find_elements(By.CLASS_NAME, "attribute_snippet")
            for i in post_date:
                all_date.append(i.text)
            for i in job_type_location:
                all_job_location.append(i.text)
            for i in job_type:
                all_job_type.append(i.text)

            button = driver.find_element(By.CSS_SELECTOR, data_attribute)
            driver.execute_script("arguments[0].click();", button)
            x += 1
        except:
            pass
    for i in all_job_location:
        if i == 'Remote':
            remote.append(i)
        elif i == 'Hybrid':
            hybrid.append(i)
        else:
            onsite.append(i)
    for i in all_job_type:
        if i == 'Part time':
            part_time.append(i)
        elif i == 'Contract':
            contract.append(i)
        elif i == 'Full-time':
            ful_time.append(i)

    for i in all_date:
        number = re.findall('\d+', i)
        for i in number:
            num = int(i)
            numeric_value.append(num)
    for i in range(len(numeric_value)):
        if numeric_value[i]< 30:
            job_this_month.append(i)
            if numeric_value[i]<8:
                job_this_week.append(i)


    total_job = len(numeric_value)
    total_job_this_month = len(job_this_month)
    total_jb_this_week = len(job_this_week)
    remote_job = len(remote) / total_job * 100
    onsite_job = len(onsite) / total_job * 100
    hybrid_job = len(hybrid) / total_job * 100
    part_time_job = len(part_time) / total_job * 100
    full_time_job = len(ful_time) / total_job * 100
    contrat_job = len(contract) / total_job * 100

    # print(total_job,total_jb_this_week,total_job_this_month,part_time_job,full_time_job,contrat_job,remote_job,onsite_job,hybrid_job)


    with open(f'indeed.txt', 'a') as f:
            f.write(f''' A summery of job posts on linkedin on qa automation in {country} \n
            The number of jobs posted on indeed on QA Automation in {country} is: {total_job} \n
            The number of jobs posted on indeed on QA Automation in {country} this month only is: {total_job_this_month} \n
            The number of jobs posted on indeed on QA Automation in {country} this week only is: {total_jb_this_week} \n
            The percentage of Remote jobs is {remote_job}%\n
            The percentage of Hybrid is {hybrid_job}%\n
            The percentage of Onsite level jobs is {onsite_job}%\n
            The percentage of full time jobs is {full_time_job}%\n
            The percentage of part time  jobs is {part_time_job}%\n
            The percentage of contrcat jobs is {contrat_job}%\n''')


country_list =['united states','united kingdom','india']
job_title_one = 'QA automation'
for i in country_list:
    indeed_data(job_title_one,i)

# indeed_data('qa automation','united states')