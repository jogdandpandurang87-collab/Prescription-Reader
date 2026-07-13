def print_analysis(data):

    print("\n========== Prescription Analysis ==========\n")

    print("Patient Name :", data.patient_name)
    print("Doctor Name :", data.doctor_name)
    print("Hospital :", data.hospital_or_clinic)
    print("Date :", data.date)
    print("Diagnosis :", data.diagnosis)

    print("\nMedicines")
    for medicine in data.medicines:
        print("-", medicine)

    print("\nDosage")
    for dose in data.dosage:
        print("-", dose)

    print("\nDuration")
    for duration in data.duration:
        print("-", duration)

    print("\nInstructions")
    for instruction in data.instructions:
        print("-", instruction)

    print("\nFollow Up :", data.follow_up_required)