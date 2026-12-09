import threading


class Patient:
    def __init__(self, patient_id, name, disease):
        self.patient_id = patient_id
        self.name = name
        self.disease = disease


def registration_thread(patient):
    print("\n[Registration] Patient ID:", patient.patient_id)
    print("[Registration] Patient Name:", patient.name)
    print("[Registration] Disease:", patient.disease)


def consultation_thread(patient):
    print(f"\n[Consultation] {patient.name} is ready for consultation regarding {patient.disease}.")


try:
    pid_text = input("Enter Patient ID: ").strip()
    if not pid_text.isdigit():
        raise ValueError("Patient ID must be numeric.")
    pid = int(pid_text)

    name = input("Enter Patient Name: ").strip()
    if name == "":
        raise ValueError("Patient name cannot be empty.")

    disease = input("Enter Disease Name: ").strip()
    if disease == "":
        raise ValueError("Disease name cannot be empty.")

    patient = Patient(pid, name, disease)

    t1 = threading.Thread(target=registration_thread, args=(patient,))
    t2 = threading.Thread(target=consultation_thread, args=(patient,))

    t1.start()
    t1.join()

    t2.start()
    t2.join()

except ValueError as e:
    print("Error:", e)