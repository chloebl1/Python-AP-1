class User :
    def __init__(self, id: int, name: str):
        self.id=id
        self.name= name

    def to_dict(self) -> dict:
        dict = {'id' : self.id, 'name' : self.name}
        return (dict)
    
    @classmethod
    def from_dict(cls, user_as_dict: dict) -> 'User':
        return (User(user_as_dict['id'], user_as_dict['name']))

#alice = (User.from_dict({'id': 41, 'name': 'Alice'}))
#print (alice.name)
