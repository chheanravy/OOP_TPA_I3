# CHHEAN Ravy | e20241154 | I3-AMS
# TP 9 | Practice 4 — Hospital Management System

class Patient:
    def __init__(self, patient_id, name):
        self.patient_id = patient_id
        self.name = name

class Doctor:
    def __init__(self, doctor_id, specialization):
        self.doctor_id = doctor_id
        self.specialization = specialization

class Appointment:
    def __init__(self, patient, doctor, date, time):
        self.patient = patient
        self.doctor = doctor
        self.date = date
        self.time = time

    def display(self):
        print(f"Patient: {self.patient.patient_id} | {self.patient.name}")
        print(f"Doctor: {self.doctor.doctor_id} | {self.doctor.specialization}")
        print(f"Date and time: {self.date} {self.time}")

class Hospital:
    def __init__(self):
        self.appointments = []

    def book_appointment(self, patient, doctor, date, time):
        appointment = Appointment(patient, doctor, date, time)
        self.appointments.append(appointment)
        return appointment

    def cancel_appointment(self, appointment):
        if appointment not in self.appointments:
            return False
        self.appointments.remove(appointment)
        return True

    def show_appointments(self):
        for appointment in self.appointments:
            appointment.display()
            print()

p1, p2 = Patient("P001", "Dara"), Patient("P002", "Sokha")
d1 = Doctor("D001", "Cardiology")
hospital = Hospital()
a1 = hospital.book_appointment(p1, d1, "2026-12-20", "09:00")
a2 = hospital.book_appointment(p2, d1, "2026-12-20", "10:00")
print("Booked appointments:")
hospital.show_appointments()
assert len(hospital.appointments) == 2 and a1.patient is p1 and a1.doctor is d1
cancelled = hospital.cancel_appointment(a1)
print("Cancellation successful:", cancelled)
print("Remaining appointments:")
hospital.show_appointments()
assert cancelled and hospital.appointments == [a2]
assert not hospital.cancel_appointment(a1)
