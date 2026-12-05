###############################################################################
# Sources
# https://pandas.pydata.org/
# https://numpy.org/
###############################################################################

###############################################################################
# pandas is a fast, powerful, flexible and easy to use open source data analysis 
# and manipulation tool, built on top of the Python programming language. 
###############################################################################
import pandas as pd

###############################################################################
#A DataFrame is a 2-dimensional data structure that can store data of 
# different types (including characters, integers, floating point values, 
# categorical data and more) in columns. It is similar to a spreadsheet, a 
# SQL table or the data.frame in R.
###############################################################################
df = pd.DataFrame(
    {
        "Name": ["CS1210", "CS1210", "CS1210", "CS1210", "CS1210","CS1210","CS1210","CS1210",
                 "CS2110", "CS2110", "CS2300", "CS2300", "CS2210", "CS2210", "CS2240","CS2240",
                 "CS2240", "CS2250", "CS2250", "CS2500"],


        "Section": ['A','B','C','F', 'G', 'H','I','OL1',
                    'A','B','A','B','A','B','A','B','OL1','A','B', 'A'],

        "Instructor": ['Cafiero', 'Connelly', 'Cafiero','Lavallee', 'Lavallee', 'Lavallee','Marthaler', 
                       'Connelly', 'Horton', 'Horton', 'Dion', 'Marthaler', 'Eddy', 'Eddy', 'Dion', 'Dion', 
                       'Cafiero', 'Cafiero', 'Cafiero', 'Horton'],

        "Enrollment" :[ 43, 47, 92, 41, 52, 50, 48, 38, 49, 48, 44, 45, 46, 48, 38, 48, 28, 42, 44, 43]

    }
)

# display table

#print(df)
# display table selectively

# print(df['Instructor'])
# print(df.Instructor)

#print(df['Instructor'][0])
#print(df.Instructor[0])

#print(df[  ['Instructor','Name']  ])

###############################################################################
# Filtering specific rows
###############################################################################

# print(    df['Instructor'] == 'Cafiero'     )
# just_clayton =df[  df['Instructor'] == 'Cafiero'  ]
# print(just_clayton)
# print(just_clayton["Enrollment"])

#print(df[df['Instructor'] == 'Cafiero'])

###############################################################################
# Operations are element-wise, no need to loop over rows.
###############################################################################
# df['Filled'] = df['Enrollment'] >= 45
# print(df)
# filled = df[  df['Filled'] == True   ]
#print(filled)
#print(filled[['Name','Section','Instructor']])

###############################################################################
# Each column in a DataFrame is a Series
# A series a one-dimensional labeled array holding data of any type
# a series has row labels but no column labels
###############################################################################
#print(df["Name"])
## OR
#print(df.Name)  

#grades = pd.Series([76,89,90,45,100], name="Scores")
#print(grades)

#students = pd.Series(['tom','jo','alex','skylar','sam'], name = "Student")
#print(students)

# #axis 0 is by 'index’, 1 is by ’columns’}, default 0
#df2 = pd.concat([students, grades], axis = 1)
#print(df2)


###############################################################################
# index-based selection
###############################################################################
# loc vs iloc
# loc gets rows (and/or columns) with particular labels.
# iloc gets rows (and/or columns) at integer locations.
# sort data by Instructor name, descending
#sorted = df.sort_values("Instructor",ascending=[False])
# print(sorted)
# print("***")
# print(sorted.loc[0])   # value 0
# print(sorted.iloc[0])  # location 0

##############################################################################
# back to whole dataframe
##############################################################################

# to get first row
#print(df.loc[:,'Enrollment'])
# print(df.loc[0]) #value at index label 0
# print(df.iloc[0]) #value at index location 0

# to get first column 
#print(df.iloc[:,0])

# #to get first 3 row of firstcolumn
#print(df.iloc[:3,0])
# #to get last 3 rows
#print(df.iloc[-3:,0])
# # or make a selection of rows
#print(df.iloc[[12,14,15],0])
#print(df.loc[0, 'Enrollment'])
###############################################################################
# label-based selection
###############################################################################
# find the enrollment of the first row
#print(df.loc[0,'Enrollment'])
# find all enrollments
#print(df.loc[:,'Enrollment'])
# select multiple columns
#print(df.loc[:, ['Name', 'Instructor']])

## Some methods on series
# print(df['Enrollment'].max())
# print(df['Enrollment'].min())
# print(df['Enrollment'].mean())

# apply method to all columns
#print(df.max())  #max of each column

#size of data frame
# print(df.size)  # total number of elements
# print(df.shape)  # (rows, columns)
# print(len(df)) # number of rows

#plant_df = pd.read_csv("planting-sites.csv")
# print(plant_df.iloc[0])

plant_df = pd.read_csv("planting-sites.csv", skiprows = 1)
#print(plant_df)
print(plant_df.nunique())
# #head and tail
#print(plant_df.head())  #first 5
#print(plant_df.head(2))  #first 2

#print(plant_df.index)
#print(plant_df.columns)

#info gives # of entries, as well as
# number of non-null entries for each series
#print(plant_df.info())
###############################################################################
# value_counts - returns a count of unique values
# normalize : bool, default False
#     If True then the object returned will contain the relative 
#           frequencies of the unique values.
# sort : bool, default True
#     Sort by frequencies.
# ascending : bool, default False
#     Sort in ascending order.
# bins : int, optional
#     Rather than count values, group them into half-open bins, a 
#           convenience for pd.cut, only works with numeric data.
# dropna : bool, default True
#     Don't include counts of NaN.
###############################################################################

#print(plant_df['landuse'].value_counts() )

#print(plant_df.landuse.value_counts())

#print(plant_df['landuse'].value_counts(sort = False))
###############################################################################
#Instead of the predefined statistics, specific combinations of aggregating 
# # statistics for given columns can be defined using the DataFrame.agg() method:
# agg = plant_df.agg(

#     {

#         "diameter": ["min", "max", "median", "mean"],

#         "height": ["min", "max", "median", "mean"],

#     }

# )
#print(agg)

#mod = plant_df.drop(columns ="modified")
#print(mod.head())
## or
mod = plant_df.drop(2, axis = 0)
# mod = plant_df.drop("modified", axis = 1)
print(mod.head())

#######################################################
# Group by 
# You call .groupby() and pass the name of the column that you want to group on.
# You use [col_name] to specify the columns on which you want to perform the actual aggregation.
########################################################
# How many non-null landuse values in each zone
# by_zone = plant_df.groupby("zone_id")["landuse"].count()
# print(by_zone.head(10))

#how many non null species in each landuse within a zone
# by_zone2 = plant_df.groupby(["zone_id","landuse"])["species"].count()
# print(by_zone2.head(20))

# for item in by_zone2:
#     print(item)



