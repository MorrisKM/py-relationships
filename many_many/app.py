from sqlalchemy import create_engine, ForeignKey, Integer, Column, String, Table
from sqlalchemy.orm import declarative_base, sessionmaker, relationship

db_url = 'sqlite:///many_many/database.db'

engine = create_engine(db_url)

session = sessionmaker(bind=engine)()

Base = declarative_base()

#association table
# student_course_link = Table('student_course', Base.metadata, 
#   Column('student_id', Integer, ForeignKey('students.id')), 
#   Column('course_id', Integer, ForeignKey('courses.id'))
# )
class StudentCourse(Base):
  __tablename__ = 'student_course'
  id = Column(Integer, primary_key=True)
  student_id = Column('student_id', Integer, ForeignKey('students.id'))
  course_id = Column('course_id', Integer, ForeignKey('courses.id'))

class Student(Base):
  __tablename__ = 'students'
  id = Column(Integer, primary_key=True)
  name = Column(String)
  courses = relationship('Course', secondary='student_course', back_populates='students')

class Course(Base):
  __tablename__ = 'courses'
  id = Column(Integer, primary_key=True)
  title = Column(String)
  students = relationship('Student', secondary='student_course', back_populates='courses')

Base.metadata.create_all(engine)

# math = Course(title='Mathematics')
# phyc = Course(title='Physics')

# bill = Student(name = 'Bill', courses = [math, phyc])
# rob = Student(name = 'Rob', courses =[math])

# session.add_all([math, phyc, bill, rob])
# session.commit()

rob = session.query(Student).filter_by(name='Rob').first()
courses = [course.title for course in rob.courses]
print(f"Rob's Courses: {','.join(courses)}")