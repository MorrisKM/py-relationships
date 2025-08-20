from sqlalchemy.orm import sessionmaker
from sqlalchemy import or_, and_, not_, func
from CRUD.models import User, engine
import random

Session = sessionmaker(bind=engine)

session = Session()

user = User(name = 'Morris', age = 30)
user2 = User(name = 'Mark', age = 31)
user3 = User(name = 'John', age = 25)
user4 = User(name = 'Munene', age = 23)

#setup fake data
names = ['Andrew', 'thomas', 'peter', 'jomba', 'mashaa', 'john']
ages = [20, 21, 25, 28, 29 , 30, 31, 32]

for x in range(20):
  user = User(name=random.choice(names), age=random.choice(ages))
  session.add(user)

session.add(user)
session.add_all([user2, user3, user4])

session.commit() #have only one in you file.