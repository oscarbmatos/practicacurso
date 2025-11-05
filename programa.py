import sqlite3
import pandas
import numpy

conexion = sqlite3.connect('dev/cademycode.db')
cursor = conexion.cursor()
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")
print(cursor.fetchall())

df_students = pandas.read_sql_query("SELECT * FROM cademycode_students", conexion)
df_courses  = pandas.read_sql_query("SELECT * FROM cademycode_courses", conexion)
df_jobs     = pandas.read_sql_query("SELECT * FROM cademycode_student_jobs", conexion)

print(df_students.head())
print(df_courses.head())
print(df_jobs.head())

#miramos si hay nulos en los dataframes
print("===================================================== .isnull")
print(df_students.isnull().values.any())
print(df_courses.isnull().values.any())
print(df_jobs.isnull().values.any())

print("===================================================== columnas con nulos")
print(df_students.columns[df_students.isna().any()].tolist())


print("===================================================== .info")

print(df_students.info())
print(df_courses.info())
print(df_jobs.info())

print("===================================================== .describe")

print(df_students.describe())
print(df_courses.describe())
print(df_jobs.describe())

with pandas.option_context('display.max_colwidth', None):
    print(df_students.head(1000))


print("===================================================== quitamos nulos")
df_students.dropna(inplace=True)
#convierte 'current_career_path_id' de object (con formato de float) a entero
#primero lo pasa a cadena, le quita los dos últimos caracteres .0 a .9 y lo
#pasa a entero
df_students['current_career_path_id'] = df_students['current_career_path_id'].astype(str).str[:-2].astype(int)
df_students['job_id'] = df_students['job_id'].astype(str).str[:-2].astype(int)


# displaying the datatypes
print(df_students.dtypes)
print(df_jobs.dtypes)

print(df_students.columns[df_students.isna().any()].tolist())


print("====================================================== merge de dataframes")
df_merged1 = pandas.merge(df_students, df_courses, left_on='current_career_path_id', right_on="career_path_id")
df_merged2 = pandas.merge(df_merged1, df_jobs, on='job_id')
print(df_merged2.head(1))

df_merged2.to_csv('out.csv')

