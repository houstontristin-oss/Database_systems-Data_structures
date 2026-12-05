'''
1. Complete the following using only Pandas

You are given a csv file containing Olympic data (olympic_data_set.csv)
Load the csv into a Pandas data frame. 
Answer the following questions:
-How many entries does the data set contain?
-Given that “Games” and “Year”/”City” is redundant, drop the “Games” column.
-How many entries are figure skaters
-How many entries are female figure skaters
-How does the average age of all athletes compare to the average age of US athletes?
-Determine the number of athletes by country.
-How many male skiers are there (there are multiple sports containing “sking”)
-Add a column named “Masters” that contains a boolean value indicating if the athlete’s age is 40 or higher.
'''

import pandas as pd

df = pd.read_csv("olympic_data_set.csv")


print(f"there are {len(df)} entries in the olympic data set") 
# number of entries in dataset
print(f" --------------------------------------------------")

df = df.drop(columns=["Games"]) 
# dropping games column
print("after removal of 'Games', the columns are:")
print(df.columns)
print(f" --------------------------------------------------")

figure_skaters = df[df["Sport"] == "Figure Skating"] 
# number of figure skater entires
print(f"there are {len(figure_skaters)} entries that are figure skaters")
print(f" --------------------------------------------------")

female_figure_skaters = figure_skaters[figure_skaters["Sex"] == "F"] 
# number of female figure skater entries
print(f"there are {len(female_figure_skaters)} female figure skaters")
print(f" --------------------------------------------------")

avg_age_all = df["Age"].mean()
# comparing avg age of all athletes to US athletes
avg_age_us = df[df["Team"] == "United States"]["Age"].mean()
print(f"the average age of all athletes is {avg_age_all:.2f}")
print(f"the average age of US athletes is {avg_age_us:.2f}")
print(f" --------------------------------------------------")

athletes_by_country = df.groupby("Team")["Name"].nunique()
# number of athletes per country
print("athletes by country")
print(athletes_by_country)
print(f" --------------------------------------------------")

male_skiers = df[(df["Sex"] == "M") & (df["Sport"].str.contains("Skiing", case=False))]
# number of male skiers
print(f"there are {len(male_skiers)} male_skiers")
print(f" --------------------------------------------------")


df["Masters"] = df["Age"] >= 40
# Add a column named “Masters” that contains a boolean value indicating if the athlete’s age is 40 or higher.
masters = df[df["Masters"]]["Name"]
print(f"the masters athletes are")  
print(masters)

