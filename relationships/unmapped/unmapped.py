#unmapped method
from sqlalchemy import create_engine, Column, ForeignKey, Integer, String
from sqlalchemy.orm import sessionmaker, declarative_base, relationship

db_url = 'sqlite:///unmapped.db'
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
  user_id = Column(ForeignKey('users.id'))
  user = relationship('User', back_populates='address')

  def __repr__(self):
    return f'<Address(id={self.id}, city="{self.city}")>'

class User(BaseModel):
  __tablename__ = 'users'

  name = Column(String)
  age = Column(Integer)
  address = relationship(Address)
  #one to one relationship
  follow_id = Column(Integer, ForeignKey('users.id'))
  following = relationship('User',secondary='following_association', primaryjoin=('FollowingAssociation.user_id == User.id'), secondaryjoin=('FollowingAssociation.following_id == User.id'))

  def __repr__(self):
    return f'<Address(id={self.id}, username="{self.name}, following={self.following}")>'

#creating an association table to avoid circular dependancy
class FollowingAssociation(BaseModel):
  __tablename__ = 'following_association'
  user_id = Column(Integer, ForeignKey('users.id'))
  following_id = Column(Integer, ForeignKey('users.id'))

Base.metadata.create_all(engine)
