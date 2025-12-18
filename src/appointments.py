from src.data_store import appointments, patients,doctors

def book_appointment(patient_id, doctor_id, date, time):

    if patient_id not in patients:
        print("Patient not found")
        return

    if doctor_id not in doctors:
        print("Doctor not found")
        return

    appointment = {
        "appointment_id": len(appointments) + 1,
        "patient_id": patient_id,
        "doctor_id": doctor_id,
        "date": date,
        "time": time
    }

    appointments[appointment["appointment_id"]] = appointment

    print(f"Appointment booked successfully! Appointment ID: {appointment['appointment_id']}")
          
def cancel_appointment(appointment_id):
    if appointment_id not in appointments:
        print("appointment not found")
        return
    del appointments[appointment_id]
    print(f"appointment {appointment_id} cancelled successfully")

def view_schedule():
    if not appointments:
     print("appointment not found")  
     return
    print("-----------APPOINMENT ---------------")
    for aid in appointments:
        app = appointments[aid]  
        print("appointment ID:",aid)
        print("patientID",app["patient_id"])
        print("doctor ID:",app["doctor_id"])
        print("date of appoinment:",app["date"])
        print("appointment time",app["time"])

def daily_appointment_list(date):  
    if  not appointments:
        print("no appointments found")
        return 
 

    for aa in appointments:
        if  appointments[aa]["date"] == date:
            print("APPOINTMENT ID IS",aa)
            print("PATIENT iD:", appointments[aa]["patient_id"])
            print("DOCTOR ID:",appointments[aa]["doctor_id"])
            print("TIME:",appointments[aa]["time"])

def  check_availability(doctor_id,time,date):
    for bb in appointments:
        vv = appointments[bb]

        if vv["doctor_id"] == doctor_id and vv["time"] == time and vv["date"] == date:
            print("doctor not available")
            return

    print("docter available")   

def view_all_appointment():
    if not appointments:
        print("no appoinment found")
        return
    print("-----------APPOINMENT ---------------")
    for aid in appointments:
        app = appointments[aid]  
        print("appointment ID:",aid)
        print("patientID",app["patient_id"])
        print("doctor ID:",app["doctor_id"])
        print("date of appoinment:",app["date"])
        print("appointment time",app["time"])
