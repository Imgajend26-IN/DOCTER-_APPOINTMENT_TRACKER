from src.data_store import patients

def register_patient(patient_id,P_name,P_age ,P_contact):
    patients[patient_id] = {
        "name": P_name,
        "age": P_age,
        "contact": P_contact
}
    print(f" YOUR REGISTER PATIENTS DETAILS:")
    print(f"patient ID:{patient_id}")
    print(f"patient name:{P_name}")
    print(f"patient age:{P_age}")
    print(f"patient contact:{P_contact}")

def patient_history(patient_id):
    if patient_id not in patients:
     print("patient not found")
     return
    print("----------------PATIENT ID---------------------------")
    patient = patients[patient_id]
    print("PATIENT ID:",patient_id)
    print("PATIENT NAME:",patient["name"])     
    print("PATIENT AGE:",patient["age"])
    print("PATIENT contact:",patient["contact"])