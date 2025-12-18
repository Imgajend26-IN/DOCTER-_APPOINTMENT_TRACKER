from src.doctors import add_doctor
from src.patients import register_patient,patient_history
from src.appointments import book_appointment,cancel_appointment,view_schedule,daily_appointment_list, check_availability,view_all_appointment        
# view_schedule,check_availibility
# from src.patients import register_patient
# from src.appointments import book_appointment
def get_valid_id():
    while True:
        pid = input("enter ID")
        if len(pid) == 5:
            return pid
        print("ID must be 5 Digit")

def get_valid_contact():
    while True:
        contact = input("enter the contact number")  
        if len(contact) == 10 and contact.isdigit():
            return contact
        print("invalid contact number")      


def main():
    while True:
        print("""
1. Add Doctor
2. Register Patient
3. Book Appointment
4. Cancel Appointment
5. View Doctor's Schedule
6. View Patient History
7. Generate Daily Appointment List
8. Check Doctor Availability
9. View All Appointments
10. Exit
""")

        choice = input("Enter your choice: ")
        if choice =="1":
            print("\n ADD NEW DOCTER")
            doctor_id = input("enter docter id:")
            name = input("enter docter name:")
            speciality = input("enter epeciality:")
            add_doctor(doctor_id,name,speciality)
        elif choice == "2":
            print("register patient:")
            patient_id = get_valid_id()
            P_name = input("enter patient name:")
            P_age = input("patient age:")
            P_contact = get_valid_contact()
            register_patient(patient_id,P_name,P_age ,P_contact)
        elif choice == "3":
            print("book appoinment:")
            patient_id = input("enter patient id:")
            doctor_id = input("enter docter id:")                                                                                                         
            date = input("enter date of appoinment:")
            time = input("enter appoinment time:")
            book_appointment(patient_id,doctor_id,date,time)
        elif choice == "4":
            try:
                appointment_id = int(input("enter your appoinment ID for cancelation:"))
                cancel_appointment(appointment_id)
            except ValueError:
                print("invalid appoinment Id ")    

            
        elif choice == "5":
              view_schedule()
        elif choice == "6":
             print("patient history")
             patient_id = input("enter patient id:")
             patient_history(patient_id)
        elif choice == "7":
          print("-----DAILY APPOINTMENT LIST---")  
          date = input("enter the date")
          daily_appointment_list(date)
        elif choice == "8":
          print("-------------------CHEACK AVAILABILITY--------------------------")
          doctor_id = input("docter id:")
          time = input("enter the time: ")
          date = input("enter date:")
          check_availability(doctor_id,time,date)
        elif choice == "9":
            view_all_appointment()  
           
        elif choice =="10":
            print("exit")
            break
        else :   
            print("invalid choice")                                                    



if __name__ == "__main__":
    main()