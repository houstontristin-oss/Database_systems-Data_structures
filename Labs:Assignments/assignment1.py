def parse_line(line):
    """
    Parses a single line of the diagnosis data file.
    Args:
        line (str): A line from the diagnosis_records.txt file.
    Returns:
        tuple or None: A tuple containing patient_id, first_name, last_name,
        date, diagnosis_code, and description if the line is valid;
        otherwise, None.
    """
    parts = line.strip().split(",")
    if len(parts) != 6:
        return None
    patient_id, first_name, last_name, date, diagnosis_code, description = parts
    return patient_id, first_name, last_name, date, diagnosis_code, description


def build_patient_profiles(filename):
    """
    Reads the diagnosis file and builds dictionaries for:
    - patient profiles with diagnoses
    - diagnosis-to-patient mapping
    - name-to-ID mapping
    Args:
        filename (str): The name of the input file.
    Returns:
        tuple: A tuple of three dictionaries:
        - profiles: patient_id → {name, diagnoses}
        - code_to_patients: diagnosis_code → patient_id set
        - name_to_id: full_name → patient_id
    """
    profiles = {}
    code_to_patients = {}
    name_to_id = {}

    with open(filename, "r") as f:
        for line in f:
            record = parse_line(line)
            if record is None:
                continue
            patient_id, first_name, last_name, date, code, desc = record
            full_name = f"{first_name} {last_name}"

            if patient_id not in profiles:
                profiles[patient_id] = {
                    "name": full_name,
                    "diagnoses": []
                }
            profiles[patient_id]["diagnoses"].append(
                {"date": date, "code": code, "desc": desc}
            )

            if code not in code_to_patients:
                code_to_patients[code] = set()
            code_to_patients[code].add(patient_id)

            name_to_id[full_name] = patient_id

    return profiles, code_to_patients, name_to_id


def top_diagnoses(code_to_patients):
    """
  Computes and prints the top 10 most common diagnoses across all patients.
 Args:
        code_to_patients (dict): A dictionary mapping diagnosis codes to patient IDs.
    """
    counts = [(code, len(patients)) for code, patients in code_to_patients.items()]
    counts.sort(key=lambda x: x[1], reverse=True)

    print("Top ten diagnoses by unique patient count:")
    for code, num in counts[:10]:
        print(f"{code}: {num} patients")


def patient_lookup(profiles, name_to_id):
    """
Allows the user to look up a patient by ID or full name and prints
 diagnostic history including counts and most recent diagnosis.
  Args:
        profiles (dict): Patient profiles with diagnosis details.
        name_to_id (dict): Mapping of full names to patient IDs.
    """
    query = input("Enter patient ID or full name: ").strip()
    if query in profiles:
        patient_id = query
    elif query in name_to_id:
        patient_id = name_to_id[query]
    else:
        print("PATIENT NOT FOUND.")
        return

    profile = profiles[patient_id]
    diag_list = profile["diagnoses"]

    diag_counter = {}
    for d in diag_list:
        code = d["code"]
        diag_counter[code] = diag_counter.get(code, 0) + 1

    recent_date = max(d["date"] for d in diag_list)

    print(f"\nPatient: {profile['name']} ({patient_id})")
    print("Diagnosis counts:")
    for code, count in diag_counter.items():
        print(f"    {code}: {count}")
    print(f"Most recent diagnosis date: {recent_date}\n")


def chronically_diagnosed(profiles):
    """
Identifies and prints patients diagnosed with the same condition
on at least 3 different dates.
Args:
      profiles (dict): Patient profiles with diagnosis details.
    """
    print("Patients with chronic diagnoses (≥ 3 dates for same condition):")
    for pid, data in profiles.items():
        diag_history = data["diagnoses"]

        code_dates = {}
        for d in diag_history:
            code = d["code"]
            if code not in code_dates:
                code_dates[code] = set()
            code_dates[code].add(d["date"])

        for code, dates in code_dates.items():
            if len(dates) >= 3:
                print(f"{data['name']} ({pid}) → {code} on {len(dates)} dates")


def main():
    filename = "diagnosis_records.txt"
    profiles, code_to_patients, name_to_id = build_patient_profiles(filename)

    while True:
        print("\nMenu:")
        print("1. Show top 10 diagnoses")
        print("2. Lookup patient")
        print("3. Show chronic diagnoses")
        print("4. Quit")

        choice = input("Enter choice: ").strip()
        if choice == "1":
            top_diagnoses(code_to_patients)
        elif choice == "2":
            patient_lookup(profiles, name_to_id)
        elif choice == "3":
            chronically_diagnosed(profiles)
        elif choice == "4":
            break
        else:
            print("Invalid choice.")


if __name__ == "__main__":
    main()
