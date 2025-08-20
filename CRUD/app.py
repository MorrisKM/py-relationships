from sqlalchemy.orm import sessionmaker
from sqlalchemy import or_, and_, not_, func
from CRUD.models import User, engine


Session = sessionmaker(bind=engine)

session = Session()

#fetching all, you can loop through users to print all users
users = session.query(User).all()

user1 = users[0]
print(user1.name)

#getting one row
filUser = session.query(User).filter_by(id=1).first() #.all() returns a list of users .one_or_none() is quite clear, if there are duplicates in the table it will raise and exception, .first() returns the first encounter
print(filUser.age)

#changing db values
# user.name = "Steroh"

#deleting records
# session.delete(user)


#ordering data by descending age and ascending name
allusers = session.query(User).order_by(User.age.desc(), User.name).all()

#filtering data, when using filter_by no comparisons only assignment age = 30, default AND(both conditions needs to be true)
users_all = session.query(User).filter(User.age >= 25, User.name == 'John').all()
#using or_ will return if either of the conditions is True
#users_all = session.query(User).filter(or_(User.age >= 25, User.name == 'John')).all()

#filtering using where and the or bitwise operator | for (or_) and & for (and_)
users_all2 = session.query(User).where((User.age >= 25) | (User.name == 'John')).all()

advusers = (
  session.query(User).where(
    or_(
      not_(User.name == 'John'),
      and_(
        User.age > 25,
        User.age < 35
      )
    )
  )
).all()


#group data method to find unique data in a column
usersage = session.query(User.age).group_by(User.age).all() #returns a list of each unique age.
usersage = session.query(User.age, func.count(User.id)).group_by(User.age).all()
print(usersage)


#chaining them together
user_tuple = (
  session.query(User.age, func.count(User.id))
  .filter(User.age > 21, User.age < 50)
  .order_by(User.age)
  .group_by(User.age)
  .all()
)
for age, count in user_tuple:
  print(f'Age: {age} = {count} users')


#another approach
only_jomba = True
group_by_age = True

users = session.query(User)

if only_jomba:
  users = users.filter(User.name == 'jomba')

if group_by_age:
  users = users.group_by(User.age)

for user in users:
  print(f'User age: {user.age}, name: {user.name}')