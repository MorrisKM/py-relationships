from sqlalchemy import create_engine, Column, ForeignKey, DateTime, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker, relationship
from datetime import datetime

db_url = 'sqlite:///hospital/database.db'
engine = create_engine(db_url)

session = sessionmaker(bind=engine)()

Base = declarative_base()

class Appointment(Base):
  __tablename__ = 'appointments'
  id = Column(Integer, primary_key=True)
  doctor_id = Column(Integer, ForeignKey('doctors.id'))
  patient_id = Column(Integer, ForeignKey('patients.id'))
  appointment_date = Column(DateTime, default=datetime.utcnow)
  notes = Column(String)

  doctor = relationship('Doctor', backref= 'appointments')
  patient = relationship('Patient', backref= 'appointments')
  
class Doctor(Base):
  __tablename__ = 'doctors'
  id = Column(Integer, primary_key=True)
  name = Column(String)
  speciality = Column(String)

class Patient(Base):
  __tablename__ = 'patients'
  id = Column(Integer, primary_key=True)
  name = Column(String)
  dob = Column(DateTime)

Base.metadata.create_all(engine)

# dr_smith = Doctor(name='Dr. Smith', speciality='Cardiology')
# john_doe = Patient(name='John Doe', dob=datetime(1990, 1, 1))

# appointment = Appointment(doctor=dr_smith, patient = john_doe, notes='Routine check-up')

# session.add_all([dr_smith, john_doe, appointment])
# session.commit()

#find all appointments for Dr. Smith
appointments_for_dr_smith = session.query(Appointment).filter(Appointment.doctor.has(name = 'Dr. Smith')).all()

print("Dr. Smith's appointments")
print(appointments_for_dr_smith)

#find all appointments for john doe
appointments_for_john_doe = session.query(Appointment).filter(Appointment.patient.has(name = 'John Doe')).all()

print("John Doe's appointments")
print(appointments_for_john_doe)