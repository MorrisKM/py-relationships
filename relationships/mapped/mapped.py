#mapped method
from sqlalchemy import create_engine, Column, ForeignKey, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, relationship, Mapped, mapped_column

db_url = 'sqlite:///mapped.db'
engine = create_engine(db_url)

session = sessionmaker(bind=engine)()

Base = declarative_base()

class BaseModel(Base):
  __abstract__ = True #other classes inherit from this without creating another table
  __allow_unmapped__ = True

  id = Column(Integer, primary_key = True)

class Address(BaseModel):
  __tablename__ = 'addresses'

  city = Column(String)
  area = Column(String)
  area_code = Column(Integer)
  user_id: Mapped[int] = mapped_column(ForeignKey('users.id'))
  user: Mapped['User'] = relationship(back_populates='address')

  def __repr__(self):
    return f'<Address(id={self.id}, city="{self.city}")>'

class User(BaseModel):
  __tablename__ = 'users'

  name = Column(String)
  age = Column(Integer)
  address: Mapped[list] = relationship('Address')

  def __repr__(self):
    return f'<Address(id={self.id}, username="{self.name}")>'


Base.metadata.create_all(engine)