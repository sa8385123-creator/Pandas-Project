import pandas as pd
import colorama

#================================================
#         Displaying Title of Application       #
#===============================================#

print(f'''{colorama.Style.BRIGHT}{colorama.Fore.GREEN}
=====================================================================
=              Welcome to Employee Data Analysis                    =
===================================================================== {colorama.Style.RESET_ALL}     ''')

#================================================
#               Reading CSV File                #
#===============================================#

employee=pd.read_csv("D:\Coding\Python Project\Pandas\Employee Data Analysis\employees.csv")

print(f'''{colorama.Style.NORMAL}{colorama.Fore.YELLOW}
=====================================================================
=                        Inspect the Dataset                        =
===================================================================== {colorama.Style.RESET_ALL}     ''')

print(f'''{colorama.Fore.LIGHTBLUE_EX}First 5 rows:

{colorama.Back.WHITE}{colorama.Fore.BLACK}{employee.head()}{colorama.Style.RESET_ALL}  

{colorama.Fore.LIGHTBLUE_EX}Last 5 rows:

{colorama.Back.WHITE}{colorama.Fore.BLACK}{employee.tail()}{colorama.Style.RESET_ALL}

{colorama.Fore.LIGHTBLUE_EX}Shape:

{colorama.Back.WHITE}{colorama.Fore.BLACK}{employee.shape}{colorama.Style.RESET_ALL}

{colorama.Fore.LIGHTBLUE_EX}Columns:

{colorama.Back.WHITE}{colorama.Fore.BLACK}{employee.columns}{colorama.Style.RESET_ALL}

{colorama.Fore.LIGHTBLUE_EX}Data Types:

{colorama.Back.WHITE}{colorama.Fore.BLACK}{employee.dtypes}{colorama.Style.RESET_ALL}

{colorama.Fore.LIGHTBLUE_EX}Statistics:

{colorama.Back.WHITE}{colorama.Fore.BLACK}{employee.describe()}{colorama.Style.RESET_ALL}
''')
print(f"{colorama.Fore.LIGHTBLUE_EX}Dataset Information:{colorama.Back.WHITE}{colorama.Fore.BLACK}")

employee.info() 
print(colorama.Style.RESET_ALL)

#================================================
#            Data Cleaning Checking             #
#===============================================#

print(f'''{colorama.Style.NORMAL}{colorama.Fore.YELLOW}
=====================================================================
=                           Data Cleaning                           =
===================================================================== {colorama.Style.RESET_ALL}     ''')

print(f'''{colorama.Fore.LIGHTBLUE_EX}Checking Missing Values:

{colorama.Back.WHITE}{colorama.Fore.BLACK}{employee.isnull()}
Note:{colorama.Fore.RED} No missing value Found{colorama.Style.RESET_ALL}

{colorama.Fore.LIGHTBLUE_EX}Checking Duplicated Rows:

{colorama.Back.WHITE}{colorama.Fore.BLACK}{employee.duplicated()}
Total Duplicated Rows:{colorama.Fore.RED}{employee.duplicated().sum()}{colorama.Style.RESET_ALL}

{colorama.Fore.LIGHTBLUE_EX}Checking Duplicated Columns:

{colorama.Back.WHITE}{colorama.Fore.BLACK}{employee.columns.duplicated()}
Total Duplicated Columns:{colorama.Fore.RED}{employee.columns.duplicated().sum()}{colorama.Style.RESET_ALL}

{colorama.Fore.LIGHTBLUE_EX}Checking Columns DataTypes:

{colorama.Back.WHITE}{colorama.Fore.BLACK}''')
employee.info()
print(f'''{colorama.Style.RESET_ALL}

{colorama.Fore.LIGHTBLUE_EX}Checking For Impossible Values:

{colorama.Back.WHITE}{colorama.Fore.BLACK}{employee["Experience"]<0,employee["Age"]<0,employee["Salary"]<0}
{colorama.Style.RESET_ALL}
''')

#================================================
#           Cleaning Data Now                   #
#===============================================#

employee_clean_data=pd.read_csv("D:\Coding\Python Project\Pandas\Employee Data Analysis\employees.csv")
employee_clean_data["Salary"]=employee_clean_data["Salary"].fillna(employee["Salary"].mean())
employee_clean_data=employee_clean_data.drop_duplicates(keep="first")
employee_clean_data["Department"]=employee_clean_data["Department"].fillna("Sales")
employee_clean_data["Salary"]=employee_clean_data["Salary"].replace(-500,employee_clean_data["Salary"].mean())

#================================================
#          Displaying Cleaning Data             #
#===============================================#

print(f''' {colorama.Style.BRIGHT}{colorama.Fore.RED} DATA IS CLEANED NOW

{colorama.Fore.GREEN}Here is the cleaned Data:{colorama.Back.WHITE}
{employee_clean_data}{colorama.Style.RESET_ALL}
      ''')
print(employee_clean_data)
#================================================
#          Displaying Company Overview          #
#===============================================#

print(f'''{colorama.Fore.YELLOW}
========================{colorama.Style.BRIGHT} Company Overview ======================={colorama.Style.RESET_ALL}

{colorama.Fore.BLUE}Total Employees:{colorama.Fore.WHITE} {employee_clean_data["Name"].count()} 
{colorama.Fore.BLUE}Average Salary:{colorama.Fore.WHITE} {employee_clean_data["Salary"].mean()}
{colorama.Fore.BLUE}Highest Salary:{colorama.Fore.WHITE} {employee_clean_data["Salary"].max()} 
{colorama.Fore.BLUE}Lowest Salary:{colorama.Fore.WHITE} {employee_clean_data["Salary"].min()} 
{colorama.Fore.BLUE}Average Age:{colorama.Fore.WHITE} {employee_clean_data["Age"].mean()} 
{colorama.Fore.BLUE}Average Experience:{colorama.Fore.WHITE} {employee_clean_data["Experience"].mean()} 
      ''')

#================================================
#          Displaying Employees Highlight       #
#===============================================#

print(f'''{colorama.Fore.YELLOW}
========================{colorama.Style.BRIGHT} Employees Highlight ======================={colorama.Style.RESET_ALL}

{colorama.Fore.BLUE}Highest Paid Employee:
{colorama.Fore.LIGHTRED_EX}Name: {colorama.Fore.WHITE} {employee_clean_data.loc[employee_clean_data["Salary"].idxmax(),"Name"]} 
{colorama.Fore.LIGHTRED_EX}Salary: {colorama.Fore.WHITE} {employee_clean_data["Salary"].max()} 

{colorama.Fore.BLUE}Lowest Paid Employee:
{colorama.Fore.LIGHTRED_EX}Name: {colorama.Fore.WHITE} {employee_clean_data.loc[employee_clean_data["Salary"].idxmin(),"Name"]} 
{colorama.Fore.LIGHTRED_EX}Salary: {colorama.Fore.WHITE} {employee_clean_data["Salary"].min()}

{colorama.Fore.BLUE}Most Experienced Employee:
{colorama.Fore.LIGHTRED_EX}Name: {colorama.Fore.WHITE} {employee_clean_data.loc[employee_clean_data["Experience"].idxmax(),"Name"]} 
{colorama.Fore.LIGHTRED_EX}Experience: {colorama.Fore.WHITE} {employee_clean_data["Experience"].max()} years

{colorama.Fore.BLUE}Youngest Employee:
{colorama.Fore.LIGHTRED_EX}Name: {colorama.Fore.WHITE} {employee_clean_data.loc[employee_clean_data["Age"].idxmin(),"Name"]} 
{colorama.Fore.LIGHTRED_EX}Age: {colorama.Fore.WHITE} {employee_clean_data["Age"].min()} years

{colorama.Fore.BLUE}oldest Employee:
{colorama.Fore.LIGHTRED_EX}Name: {colorama.Fore.WHITE} {employee_clean_data.loc[employee_clean_data["Age"].idxmax(),"Name"]} 
{colorama.Fore.LIGHTRED_EX}Age: {colorama.Fore.WHITE} {employee_clean_data["Age"].max()} years

      ''')

#================================================
#               Department Analysis             #
#===============================================#

print(f'''{colorama.Fore.YELLOW}
========================{colorama.Style.BRIGHT} Department Analysis ======================={colorama.Style.RESET_ALL}

{colorama.Fore.BLUE}Number of Employees in every Department:
{colorama.Fore.LIGHTRED_EX}{colorama.Fore.GREEN} {employee_clean_data.groupby("Department")["Name"].count()}{colorama.Style.RESET_ALL}

{colorama.Fore.BLUE}Average Salary of each Department:
{colorama.Fore.LIGHTRED_EX}{colorama.Fore.GREEN} {employee_clean_data.groupby("Department")["Salary"].mean().round(2)}{colorama.Style.RESET_ALL}

{colorama.Fore.BLUE}Highest Salary of each Department:
{colorama.Fore.LIGHTRED_EX}{colorama.Fore.GREEN} {employee_clean_data.groupby("Department")["Salary"].max().round(2)}{colorama.Style.RESET_ALL}

{colorama.Fore.BLUE}Average Experience of each Department:
{colorama.Fore.LIGHTRED_EX}{colorama.Fore.GREEN} {employee_clean_data.groupby("Department")["Experience"].mean().round(2)}{colorama.Style.RESET_ALL}

''')

#================================================
#               Filtering                       #
#===============================================#

print(f'''{colorama.Fore.YELLOW}
========================{colorama.Style.BRIGHT} Filtering Records ======================={colorama.Style.RESET_ALL}

{colorama.Fore.BLUE}Employees with salary greater than 70,000:

{colorama.Fore.BLACK}{colorama.Back.WHITE} {employee_clean_data[employee_clean_data["Salary"]>70000]}{colorama.Style.RESET_ALL}

{colorama.Fore.BLUE}Employees from the IT department:

{colorama.Fore.BLACK}{colorama.Back.WHITE} {employee_clean_data[employee_clean_data["Department"]=="IT"]}{colorama.Style.RESET_ALL}

{colorama.Fore.BLUE}Employees with experience greater than or equal to 5 years:

{colorama.Fore.BLACK}{colorama.Back.WHITE} {employee_clean_data[employee_clean_data["Experience"]>=5]}{colorama.Style.RESET_ALL}
''')

#================================================
#                   Sorting                     #
#===============================================#

print(f'''{colorama.Fore.YELLOW}
========================{colorama.Style.BRIGHT} Sorting Records ======================={colorama.Style.RESET_ALL}

{colorama.Fore.BLUE}Employees sorted by Salary (highest → lowest):

{colorama.Fore.BLACK}{colorama.Back.WHITE} {employee_clean_data.sort_values('Salary',ascending=False)}{colorama.Style.RESET_ALL}

{colorama.Fore.BLUE}Employees sorted by Age (youngest → oldest):

{colorama.Fore.BLACK}{colorama.Back.WHITE} {employee_clean_data.sort_values('Age',ascending=True)}{colorama.Style.RESET_ALL}


''')

employee_clean_data["Tax"]=(10*employee_clean_data["Salary"])/100

#================================================
#                Tax Report                     #
#===============================================#

print(f'''{colorama.Fore.YELLOW}
========================{colorama.Style.BRIGHT} Tax Reports ======================={colorama.Style.RESET_ALL}

{colorama.Fore.BLACK}{colorama.Back.WHITE} {employee_clean_data[["Name","Department","Salary","Tax"]]}{colorama.Style.RESET_ALL}
''')

employee_clean_data.to_csv(
    "employees_cleaned.csv",
    index=False
)

print(f'''{colorama.Style.BRIGHT}{colorama.Fore.YELLOW}
=============================================================
       Employee Data Analysis Completed Successful
============================================================={colorama.Style.RESET_ALL}
{colorama.Style.NORMAL}{colorama.Fore.GREEN}
✓ Dataset Loaded
✓ Dataset Inspected
✓ Data Cleaned
✓ Employee Analysis Completed
✓ Department Analysis Completed
✓ Filtering Completed
✓ Sorting Completed
✓ Tax Report Generated
✓ Clean Dataset Exported Successfully

{colorama.Fore.RED}File Saved As:{colorama.Style.RESET_ALL}
{colorama.Fore.WHITE}employees_cleaned.csv{colorama.Style.RESET_ALL}

{colorama.Fore.CYAN}Thank you for using Employee Data Analysis System.{colorama.Style.RESET_ALL}
      ''')