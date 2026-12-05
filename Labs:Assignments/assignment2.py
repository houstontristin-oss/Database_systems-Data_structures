'''
You will be completing the same programming assignment completed in Programming Assignment #1, this time using the
Pandas and csv libraries. Load all the data files into dataframes, do not use any dictionaries. You will then accomplish
the same tasks in Assignment #1.
The same functions are required, modifying parameters and documentation as appropriate.
The sample output should be the same (sample run included in this document). Note for menu option #1, the diagnoses
should be sorted by count, highest to lowest. For menu option #2, be sure the data is the same, however, order is not
important.
'''

import pandas as pd
from collections import Counter

def load_data(filename):
    """
Loads the diagnosis records into a Pandas DataFrame.
Args:
    1
    filename (str): Path to the diagnosis_records.txt file.
Returns:
    pd.DataFrame: DataFrame with columns [patient_id, first_name, last_name, date, code, description].
    """
    df = pd.read_csv(
        filename,
        names=["patient_id", "first_name", "last_name", "date", "code", "description"],
        dtype=str
    )
    return df


def top_diagnoses(df):
    """
Computes and prints the top 10 most common diagnoses across all patients.
Args:
        df (pd.DataFrame): Diagnosis records DataFrame.
    """
    counts = df.groupby("code")["patient_id"].nunique().sort_values(ascending=False).head(10)
    print("top ten diagnoses by unique patient count:")
    for code, num in counts.items():
        print(f"{code}: {num} patients")


def patient_lookup(df):
    """
Allows the user to look up a patient by ID or full name and prints diagnostic history
including counts and most recent diagnosis.
Args:
df (pd.DataFrame): Diagnosis records DataFrame.
    """
    query = input("enter patient ID or full name: ").strip()

    # Match by patient_id or by full name
    patient_df = df[(df["patient_id"] == query) |
                    ((df["first_name"] + " " + df["last_name"]) == query)]

    if patient_df.empty:
        print("PATIENT NOT FOUND.")
        return

    patient_name = f"{patient_df.iloc[0]['first_name']} {patient_df.iloc[0]['last_name']}"
    patient_id = patient_df.iloc[0]["patient_id"]

    diag_counts = patient_df["code"].value_counts()
    recent_date = patient_df["date"].max()

    print(f"\nPatient: {patient_name} ({patient_id})")
    print("diagnosis counts:")
    for code, count in diag_counts.items():
        print(f"    {code}: {count}")
    print(f"Most recent diagnosis date: {recent_date}\n")


def chronically_diagnosed(df):
    """
Identifies and prints patients diagnosed with the same condition on at least 3 different dates.
Args:
df (pd.DataFrame): Diagnosis records DataFrame.
    """
    print("Patients with chronic diagnoses (≥ 3 dates for same condition):")

    grouped = df.groupby(["patient_id", "code"])["date"].nunique().reset_index()
    chronic = grouped[grouped["date"] >= 3]

    for _, row in chronic.iterrows():
        patient_df = df[df["patient_id"] == row["patient_id"]].iloc[0]
        name = f"{patient_df['first_name']} {patient_df['last_name']}"
        print(f"{name} ({row['patient_id']}) → {row['code']} on {row['date']} dates")


def main():
    filename = "diagnosis_records.txt"
    df = load_data(filename)

    while True:
        print("\nMenu:")
        print("1. Show top 10 diagnoses")
        print("2. Lookup patient")
        print("3. Show chronic diagnoses")
        print("4. Quit")

        choice = input("Enter choice: ").strip()
        if choice == "1":
            top_diagnoses(df)
        elif choice == "2":
            patient_lookup(df)
        elif choice == "3":
            chronically_diagnosed(df)
        elif choice == "4":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
