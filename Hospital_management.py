import threading

# Create Patient class
class Patient:
    def __init__(self, patient_id, patient_name, disease_name):
        self.patient_id = patient_id
        self.patient_name = patient_name
        self.disease_name = disease_name

    # Registration Thread function
    def registration(self):
        print("\n----- Patient Registration -----")
        print("Patient ID:", self.patient_id)
        print("Patient Name:", self.patient_name)
        print("Disease Name:", self.disease_name)

    # Consultation Thread function
    def consultation(self):
        print("\n----- Consultation Details -----")
        print("Patient Name:", self.patient_name)
        print("Consultation Status: Consultation Started")


try:
    # Accept patient details
    patient_id = input("Enter Patient ID: ")

    if not patient_id.isdigit():
        raise ValueError("Patient ID should be numeric")

    patient_name = input("Enter Patient Name: ")

    if patient_name.strip() == "":
        raise ValueError("Patient Name should not be empty")

    disease_name = input("Enter Disease Name: ")

    if disease_name.strip() == "":
        raise ValueError("Disease Name should not be empty")

    # Create Patient object
    p = Patient(patient_id, patient_name, disease_name)

    # Create two threads
    t1 = threading.Thread(target=p.registration)
    t2 = threading.Thread(target=p.consultation)

    # Start threads
    t1.start()
    t2.start()

    # Wait for both threads
    t1.join()
    t2.join()

except ValueError as e:
    print("Error:", e)

except Exception:
    print("Invalid Input Type")