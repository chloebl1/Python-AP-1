# Créé par compteadmin, le 27/10/2026 en Python 3.7
import datetime as dt
import json
from colorama import Fore

server_data = {
    'users': [
        {'id': 41, 'name': 'Alice'},
        {'id': 23, 'name': 'Bob'}
    ],
    'channels': [
        {'id': 12, 'name': 'Town square', 'member_ids': [41, 23]}
    ],
    'messages': [
        {
            'id': 18,
            'reception_date': dt.datetime.now(),
            'sender_id': 41,
            'channel': 12,
            'content': 'Hi 👋'
        }
    ]
}

class User :
    def __init__(self, id: int, name: str):
        self.id=id
        self.name= name

    def to_dict(self) -> dict :
        dict = {'id' : self.id, 'name' : self.name}
        return (dict)
    
    @classmethod
    def from_dict(cls, user_as_dict: dict) -> 'User':
        return(User(user_as_dict['id'], user_as_dict['name']))


class Channel :
    def __init__(self, id: int, name: str, member_ids:list):
        self.id=id
        self.name= name
        self.member_ids = member_ids

    def to_dict(self) -> dict:
        dict = {'id' : self.id, 'name' : self.name, "member_ids" : self.member_ids }
        return (dict)
    
    @classmethod
    def from_dict(cls, user_as_dict: dict) -> 'User':
        return (Channel(user_as_dict['id'], user_as_dict['name'], user_as_dict['member_ids']))
    
class Message :
    def __init__(self, id: int, reception_date: str, sender_id: int, channel: int, content: str):
        self.id=id
        self.reception_date=reception_date
        self.sender_id=sender_id
        self.channel=channel
        self.content = content

    def to_dict(self) -> dict:
        dict = {'id' : self.id, 'reception_date' : self.reception_date, "sender_id" : self.sender_id, "channel" : self.channel, 'content' :self.content }
        return (dict)
        
    @classmethod
    def from_dict(cls, user_as_dict: dict) -> 'User':
        return (Message(user_as_dict['id'], user_as_dict['reception_date'], user_as_dict['sender_id'], user_as_dict['channel'], user_as_dict['content']))


def load_server_data_from_file () :
    data = json.load(open("storage.json"))
    L=[]

    L_user=[]
    for user_dict in data['users'] :
        L_user.append (User.from_dict(user_dict))

    L_channel=[]
    for channel_dict in data['channels'] :
        L_channel.append(Channel.from_dict(channel_dict))

    L_message=[]
    for message_dict in data['messages'] :
        L_message.append (Message.from_dict(message_dict))

    L.append(L_user)
    L.append(L_channel)
    L.append(L_message)
    
    return (L)

server_data = load_server_data_from_file ()


#ajouter des utilisateurs
def see_user () :
    L=""
    for user in server_data[0] :
        L+=str(user.id)+ ". " + user.name+ "\n"
    print ('\nLes utilisateurs sont :\n',L)
    return()



#retour au menu principal
def retour () : 
    choix = input("\nr : Retour ?\n")      
    if choix == "r" :
        fonction()
    return()


#voir les groupes
def see_channels() :
    L=""
    for channel in server_data[1] :
        L+=str(channel.id)+ ". " + channel.name+ "\n"
    print('\nLes groupes sont :\n', L)    
    return()       


#voir les messages
def see_messages(groupe) :
    L=[]
    bool = False
    for messages in server_data[2] :
        if str(messages.channel) == groupe :
            bool = True
            for user in server_data[0] :
                if messages.sender_id == user.id :
                    L.append ((messages.reception_date, user.name, messages.content))
    #def obtenir_date(x):
        #return x[0]
    L_triee= sorted (L, key=lambda x: x[2])
    print ("Les messages de ce groupe sont : \n")
    for i in range (len(L_triee)) :
        print(Fore.LIGHTBLACK_EX + str(L[i][0]) + " : " + Fore.BLUE + str(L[i][1]) + Fore.RESET + "-->" + str(L[i][2]))

    if not bool:
        print("L'id entré n'est pas relié à un groupe ou le groupe ne comporte pas de messages")
    return ()


#ajouter un utilisateur
def add_user() :
    nom = input ("Quel est le nom de l'utilisateur que vous souhaitez ajouter ?")
    bool = False            # on lui attribue un id valable (pas déjà utilisé)
    identifiant = 0
    while not bool :
        identifiant+=1
        bool = True
        for user in server_data[0] :
            if user.id == identifiant :
                bool = False

    server_data [0].append ({'id': identifiant, 'name': nom})
    serialisation(server_data)
    return()


#ajouter un groupe
def add_channel() :
    nom = input ("Quel est le nom du groupe que vous souhaitez ajouter ?")
        
    bool = False            # on lui attribue un id valable (pas déjà utilisé)
    identifiant = 0
    while not bool :
        identifiant+=1
        bool = True
        for channel in server_data[1] :
            if channel.id == identifiant :
                bool = False

    L=""
    for user in server_data [0] :
        L+=str(user.id) + ". " + user.name+ "\n"
    print ('\nLes utilisateurs sont :\n', L)
    member = input ("Quel est l'id des personnes que vous souhaitez ajouter dans le groupe?")
    server_data [1].append ({'id': identifiant, 'name': nom, 'member_ids' : member})
    while member != 'non' : 
        member = input ("Souhaitez vous ajouter quelqu'un d'autre ?\nSi oui, tapez son id\nSi non, tapez non\n")
        server_data [1].append ({'id': identifiant, 'name': nom, 'member_ids' : member})
    serialisation(server_data)
    return()

#ajouter des messages dans un groupe
def add_messages(id_groupe) :
    print ("Les utilisateurs de ce groupe sont :\n", see_users_groupe (id_groupe))
    id_sender = input ("Quel est votre id ? ")
    content = input ("Ecrivez votre message : ")
    reception_date = dt.datetime.now()


           # on attribue au message un id valable (pas déjà utilisé)
    identifiant = 0
    while not bool :
        identifiant+=1
        bool = True
        for channel in server_data[2] :
                if channel.id == identifiant :
                    bool = False

    server_data [2] ({'id': identifiant, 'reception_date': str(reception_date)[:19], 'sender_id' : int(id_sender), 'channel' : int(id_groupe), 'content' : content })
    serialisation(server_data)
    return()


#afficher les utilisateurs d'un groupe
def see_users_groupe (id_groupe) :
    L=""
    for channel in server_data[1] :
        if str(channel.id) == id_groupe :
            L_users = channel.member_ids 
    for id_membres in L_users :
        for id_membres2 in server_data[0] :
            if id_membres == id_membres2.id :
                L+=str(id_membres)+". "+str(id_membres2.name)+"\n"
    return (L)
        



##################################--FONCTION--########################################################################""

def fonction () :
    print('=== Messenger ===')
    print('x. Leave | u : See Users | c : See Channels | +u : Add User | +c : Add Channel' )
    choice = input('Select an option: ')

    if choice == 'x':
        print('Bye!')

    #Afficher les utilisateurs
    elif choice == 'u' :  
        see_user()
        retour()
              
    #Afficher les groupes        
    elif choice == 'c':
        see_channels()        

        # Afficher les messages d'un groupe
        choix2 = input("\nmg : Voir les messages d'un groupe\nr : retour\n")

        if choix2 == "r" :     #Menu principal
            fonction()

        #Voir les messages d'un groupe
        elif choix2 == 'mg' :
            id_groupe = input ("\nEntrez l'id du groupe dont vous souhaitez voir les messages : " )
            see_messages(id_groupe)
            choix3 = input("\n+m : ajouter un message dans ce groupe\nr : retour\n")
            if choix3 == "r" :
                fonction()

            elif choix3 == "+m" :
                add_messages (id_groupe)
                retour()

 

    #Ajouter un utilisateur            
    elif choice == "+u" :
        add_user()
        retour()
        

    # Ajouter un groupe
    elif choice == "+c" :
        add_channel()
        retour()


    else:
        print('Unknown option:', choice)

        retour()


    return()


def serialisation(server_data):
    L_user=[]
    for user in server_data[0] :
        L_user.append(User.to_dict(user))

    L_channel=[]
    for channel in server_data[1] :
        L_channel.append(Channel.to_dict(channel))

    L_message=[]
    for message in server_data[2] :
        L_message.append(Message.to_dict(message))

    dict_tot = {"users" : L_user, "channels" : L_channel, "messages" : L_message}

    with open("storage.json", "w", encoding="utf-8") as f:
        json.dump(dict_tot, f, ensure_ascii=False, indent=4)


fonction()