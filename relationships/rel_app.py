from relations.unmapped.unmapped import Address, session, User

# Creating users
user1 = User(name='Morris', age = 23)
user2 = User(name = 'Kamaa', age = 21)
user3 = User(name='Alex', age = 25)

#creating addresses
address1 = Address(city = 'Nairobi', area = 'Kasarani', area_code = '17b')
address2 = Address(city = 'Nairobi', area = 'Karen', area_code = '7a')
address3 = Address(city = 'Nairobi', area = 'Westlands', area_code = '15c')

#Associating addresses with users
user1.address.extend([address1, address2])
user2.address.append(address3)

#Creating relationships
user1.following.append(user2)
user2.following.append(user3)
user3.following.append(user1)

session.add_all([user1, user2, user3])
session.commit()

print(f'{user1.address}')
print(f'{user1.following}')
print(f'{address1.user}')