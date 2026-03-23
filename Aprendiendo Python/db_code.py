import sqlite3
import pandas as pd

conn = sqlite3.connect('STAFF.db')
table_name = 'Departments'
attribute_list = ['DEPT_ID', 'DEP_NAME', 'MANAGER_ID', 'LOC_ID']

dept_attribute_list = ['DEPT_ID', 'DEP_NAME', 'MANAGER_ID', 'LOC_ID']
dept_file_path = '/home/project/Departments.csv'
df_dept = pd.read_csv(dept_file_path, names=dept_attribute_list)
df_dept.to_sql('Departments', conn, if_exists='replace', index=False)
print('Departments table ready')

data_dict = {'DEPT_ID': [9],
             'DEP_NAME': ['Aseguramiento de Calidad'],
             'MANAGER_ID': [30010],
             'LOC_ID': ['L0010']}
df_append = pd.DataFrame(data_dict)
df_append.to_sql('Departments', conn, if_exists='append', index=False)
print('Data appended successfully')

print(pd.read_sql("SELECT * FROM Departments", conn))
print(pd.read_sql("SELECT DEP_NAME FROM Departments", conn))
print(pd.read_sql("SELECT COUNT(*) FROM Departments", conn))

conn.close()
