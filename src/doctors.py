from src.data_store import doctors

def add_doctor(doctor_id,name,specility):
   doctors[doctor_id] = {
      "name": name,
      "speciality": specility 
   }
   print(f"Docter {name} added successfully with id : {doctor_id} ")


    