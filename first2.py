
#-------------- @librari_project ---------------

##-----------working_with_file------------##

from datetime import datetime
import json

#list of books:-------------------------------

list_book =[{"name":"phizik",
"cost":1000,
"id":1234,
"publisher":"amin",
'status':'mojood',
'time':''},
{"name":"math",
"avalavle_count":25,
"id":1235,
"status":"avalable",
"publisher":"nima",
'time':''},
{'name':'dini',
'avalable_count':20,
'id':'ab145',
'publisher':'sana',
'status':'mojod',
'time':''}]


#list_of users:-----------------------------

Users=[user1:={"username" :"bahman",
"password":"789a",
"full_name" :"bahman_babai",
"role" :"user",
'books' : []},
user2:={"username":"amin",
"password":"567b",
"full_name":"amim_rahmani",
"role":"admin",
'books':[]},
user3:={"usernam" :"ahmad1",
"password":"ap365",
"full_name" :"ahmad_amini",
"role" :"ketabdar",
'books' : []}]

#list_of loans :----------------------------------

loans=[{"username":"nima",
"book_titel": "tarikh",
"date" : "12-7",
"status" : "pending"
}]

#---------------login_system--------------------------

def login():
    global m 
    global y
    m = True
    y = False
    while m:
        name = input("enter your user name : ")
        password = input("enter your pass pleas : ")
        try:
            for i in Users:
                if i["username"]==name and i["password"]==password:
                    y=True
                    print("\n\ntabrik! you succesfully login\n\n")
                    m = False
                    break

        except:
            print('\n your user name or password is wrong! pleas try agan \n')
            part2 = input('do you want to chang your acunt?')

#-------------file handeling-------------

def save_chang():
    with open('book.json','w') as b_file:
        json.dump(list_book,b_file)
    with open('user.json','w') as u_file:
        json.dump(Users,u_file)
    with open('loan.json','w') as l_file:
        json.dump(loans,l_file)
save_chang()

#-----------------add_book---------------------------

def add_book():
    name= input("enter the name of book:")
    publisher=input("enter the publisher:")
    id =input("enter the book Id: ")
    cost = ("enter the pric of book: ")
    list_book.append({"name":name,
    "id":id,
    "publisher":publisher,
    "cost":cost
    })
    save_chang()

#---------------chang_book-----------------------

def chang(id) :
    for n in list_book:
        if n["id"]==id:
            print(n)
            name_jadid=input("enter the new name")
            new_publisher=input("enter the new publisher")
            new_id=input("enter the new id")
            jadid ={ "name":name_jadid,
            "publisher":new_publisher,
            "id":new_id,
            "cost":new_cost
            }
            list_book.remove(n)
            list_book.append(jadid)
    save_chang()

#----------------add_user------------------

def add_user():
    username=input("enter user name:")
    full_name=input(" enter fullname:")
    password=input("user pass:")
    role=input("enter user role:")
    
    Users.append(new_user:={"username":username,
    "full_name":full_name,
    "password":password,
    "role":role})
    save_chang()
       
#----------------chang_user---------------

def chang_user(a):
    for i in Users:
        if i["user_name"]==a:
            print(i)
            user = i         
            new_username=input("enter user name:")
            new_full_name=input(" enter fullname:")
            new_password=input("user pass:")
            new_role=input("enter user role:")
            Users.remove(user)
            Users.append({"username":new_username,"full_name":new_full_name,"password":new_password,"role":new_role})
    save_chang()
    
#---------serch--------------------

def find_book(name):
    id = input('if you now the id of this book enter it : (no,if yo dont!)')
    for i in list_book:
        if id == i['id'] and id != 'no':
                print(i)
                print('*** i think this is what you want ***')
        elif name in i["name"]:
            print(i)
            print('\n ------------------------------------------- \n')
            return True
        else:
            print("sarry your book not exist ")
            return False
    save_chang()       

#---------------amanat--------------------

list_amanat=[]
darkhast_amanat = {}
        
def amanat(esm,username):
    for i in list_book:
        if i["id"]==esm or esm in i['name']:
            print(i)
            anser = input(' you want dis? (yes/no)')
            if anser == 'no':
                pass
            else:
                print('your request send to admin')
                i['time']=str(datetime.now())
                list_amanat.append(i)
                darkhast_amanat.update({esm:username})
                break
    save_chang()            
        
#---------------tamdid----------------------

list_tamdid=[]
        
def tamdid(a):
    for i in list_book:
        if i['name']== a :
            list_tamdid.append(i)
            break
    print("your request will send to admin pleas wait for his anser!")
    print(f"if he accept  you can have {a} for one weak mor ")
    save_chang()
                   
#------------------all_program_code-----------------#         

#member-------------------------------------------------------------------------

print('hello! , welcom to our library \n\n')
edame = 'yes'
part2 = 'no'
m = True
y = False
while True:
    if edame=='yes':
        print("select one of this: \n  1) member \n 2) admin \n 3) ketabdar \n")
        role = input(' : ')
        if role == "1":
            while m:
                name = input("enter your user name : ")
                password = input("enter your pass pleas : ")
                try:
                    for i in Users:
                        if i["username"]==name and i["password"]==password:
                            y=True
                            print("\n\ntabrik! you succesfully login\n\n")
                            m = False
                            break
                    if y:
                        print('you could do one of this: \n 1) serch for a book \n 2) darkhast_amanat \n 3) darkhast_tamdid \n 4) list_ketab \n 5) exit \n \n ')
                        kar = ["find_book","amanat","exit","tamdid","list_amanat"]
                        kar2 = ['1','2','3','4','5']
                        while True:
                            amal = input("what do you want :")
                            if amal in kar2:
                                if amal == '1' :
                                    book_name= input("enter the name of book :")
                                    find_book(book_name)
                                if amal=='2':
                                    book_name= input("enter the name of book :")
                                    if find_book(book_name):
                                        amanat(book_name,name)
                                    else :
                                        print("sarry we dont have it !")
                                if amal == '3':
                                        book_name= input("enter the name of book :")
                                        if find_book(book_name):
                                            tamdid(book_name)
                                        else:
                                            print("it is not exist !")
                                if amal == '4':
                                    try:
                                        for i in Users:
                                            if i['username']== name and i['password'] == password:
                                                if i['books'] == []:
                                                    print('you dont have any book! ')
                                                else:
                                                    print(i['books'])
                                    except:
                                        pass
                                                    
                                                
                                if amal == '5':
                                    print('you logwd out secsesfully!')
                                    part2 = input('do you want to chang your acunt?')
                                    second_time = True
                                    break
                except:
                    print('\n your user name or password is wrong! pleas try agan \n')
                    part2 = input('do you want to chang your acunt?')
        
#admin---------------------------------------------------------------------------

    
    if role == "2" :
        m = True
        y = False
        part2='yes'
        second_time = False
    if part2 == 'yes':
        if second_time:
            print("select one of this: \n  1) member \n 2) admin \n 3) ketabdar \n")
            role = input(' : ')
            if role == '2':
                login()
        else:
            login()
        if y:
            kar_admin=["add_book","see_darkhast_amanat","see_tammdid","chang_book","add_user","chang_user",'exit']
            kar_admin2 = ['1','2','3','4','5','6','7']
            while True:
                print('you could do one of this: \n 1) insert a new book \n 2) see list_drkhast_amanat \n 3) darkhast_tamdid \n 4) chang_a_book \n 5) add_user \n 6) chang_user \n 7) exit \n \n')
                amal_admin=input("what do you want to do ? ")
                if amal_admin in kar_admin2:
                    if amal_admin=="1":
                        add_book()
                    elif amal_admin=="2":
                        mood = input("do you want to anser to request? (yes/no)")
                        if mood == 'yes':
                            for i in list_amanat:
                                print(i)
                                pasokh = input('do you agree with this:')
                                if pasokh == 'yes':
                                    i['status']='gerfte_shode'
                                    for i in darkhast_amanat:
                                        for j in list_amanat:
                                            if j['name']==i:
                                                ketab = j['name']
                                                person = darkhast_amanat.get(j)
                                                break
                                        for k in Users:
                                            if k['username']==person:
                                                k['books'].append(ketab)
                                                darkhast_amanat.pop(i)
                                                break
                                    list_amanat.remove(i)            
                                else:
                                    darkhast_amanat.pop(i['name'])
                                    list_amanat.remove(i)
                        else:
                            print(darkhast_amanat)

                    elif amal_admin=="3":
                        print(list_tamdid)
                        for i in list_tamdid:
                            javab=input("do you accept it ?")
                            if javab=="yes":
                                i['time']=datetime.now()
                                list_tamdid.remove(i)  
                            else:
                                list_tamdid.remove()
                                i['status']='mojood'
                                        
                    elif amal_admin=="4":
                        m = input("which book do you want to chang ? enter the id pleas")
                        if find_book(m):
                            chang(m)
                                    
                    elif amal_admin=="5":
                        add_user()
                    elif amal_admin=="6":
                            n_user=input("which user do you whant to chang ? enter the username pleas :")
                            chang_user(n_user)
                    elif amal_admin=="7":
                        break
        edame3 = input('do you want to continiu? (yes/no)')
    else:
        break

#ketabdar------------------------------------------------------------------------
    
    if edame3 == 'yes':
        print("select one of this: \n  1) member \n 2) admin \n 3) ketabdar \n")
        role = input(' : ')
        if role == "3" :
            name = input("enter your user name : ")
            password = input("enter your pass pleas : ")

            for i in Users:
                if i["username"]==name and i["password"]==password and i['role']=='ketabdar':
                    print("tabrik! you succesfully login")
                    break
            kar_ketabdar=["add_book","see_darkhast","see_tammdid","chang_book"]
            kar_ketabdar2=['1','2','3','4','5']
            while True:
                print("you can do one of this work: \n  1) insert_new_book \n 2) see_darkhast_amanat \n 3) see_darkhast_tamdid \n  4) chang_a_book  \n 5) exit \n\n ")
                amal_ketabdar=input("what do you want to do ? ")
                if amal_ketabdar in kar_ketabdar2:
                    if amal_ketabdar=="1":
                        add_book()
                    elif amal_ketabdar=="2":
                        mood = input("do you want to anser to request? (yes/no)")
                        if mood == 'yes':
                            for i in list_amanat:
                                print(i)
                                pasokh = input('do you agree with this:')
                                if pasokh == 'yes':
                                    i['status']='gerfte_shode'
                                    for i in darkhast_amanat:
                                        for j in list_amanat:
                                            if j['name']==i:
                                                ketab = j['name']
                                                person = darkhast_amanat.get(j)
                                                break
                                        for k in Users:
                                            if k['username']==person:
                                                k['books'].append(ketab)
                                                darkhast_amanat.pop(i)
                                                break
                                    list_amanat.remove(i)            
                                else:
                                    darkhast_amanat.pop(i['name'])
                                    list_amanat.remove(i)
                        else:
                            print(darkhast_amanat)
    
                    elif amal_ketabdar=="3":
                        print(list_tamdid)
                        for i in list_tamdid:
                            javab=input("do you accept it ?")
                            if javab=="yes":
                                i['time']=datetime.now()
                                list_tamdid.remove(i)  
                            else:
                                list_tamdid.remove()
                                i['status']='mojood'

                    elif amal_ketabdar=="4":
                        m = input("which book doyou want to chang ? enter the id pleas")
                        if find_book(m):
                            chang(m)
                    elif amal_ketabdar=="5":
                        break                  
    else:
        break                                    
                            
                            
                            
                
                
