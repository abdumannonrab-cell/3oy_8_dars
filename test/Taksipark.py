


class User:
    def __init__(self, name, phone, seria, age):
        self.username = name
        self.phone = phone
        self.seria = seria
        self.age = age
        self.password = 0000
        self.is_active = True
        self.is_admin = False

    def edit(self):
        field = input(' 1:username\n 2:phone \n 3:age: \n 4:password :')
        new_field = input('new : ')
        if field == '1':
            self.username = new_field
        elif field == '2':
            self.phone = new_field
        elif field == '3':
            self.age = new_field
        elif field == '4':
            self.password = int(new_field)

u1 = User('user',12345,12345,54)
class Car:
    def __init__(self, model, brand, year, seria, ):
        self.model = model
        self.brand = brand
        self.year = year
        self.seria = seria
        self.is_active = True
class Order:
    def __init__(self, user_id, car_id, date_start, date_end):
        self.user_id = user_id
        self.car_id = car_id
        self.date_start = date_start
        self.date_end = date_end
        self.is_active = True


class Park:
    def __init__(self, title):
        self.title = title
        self.users = []
        self.cars = []
        self.orders = []
    def rent_car(self):
        tanlang=input("car_seria")
        my_car=None
        T=False
        for i in self.cars:
            if i.is_active==True and i.seria==tanlang:
                my_car=i
                print(f"model:{i.model} brand:{i.brand} year:{i.year} seria:{i.seria}")
                T=True
        x=False
        user_seria=None
        if T:
            user=input("name")
            for j in  self.users:
                if j.is_active==True and j.username==user :
                    user_seria=j.seria
                    j.is_active=False
                    x=True
        else:
            print("bo'sh moshina yo'q")
        if x:
            user_id =user_seria
            car_id=my_car.seria
            date_start = input("date_start")
            date_end = input("date_end")
            addorder = Order(user_id,car_id,date_start, date_end)
            my_car.is_active=False
            self.orders.append(addorder)
        else:
            print("name topilmadi")
    def delete_rent(self):
        tanlang=input(("user_id kiriting"))
        x=None
        for i in self.orders:
            if i.user_id==tanlang :
                i.is_active=True
                x=i.car_id
            else:
                print("user topilmadi")
        for j in self.cars:
            if x==j.seria:
                j.is_active=True
            elif x==None:
                pass
            else:
                print("xato")
    def public_cars(self):
        count = 0
        for item in self.cars:
            if item.is_active:
                count += 1
                print(f'{count}. model: {item.model} brand:{item.brand} is_active:{item.is_active}')
    def add_user(self):
        name =input('username:')
        phone =input('phone:')
        seria =input('seria:')
        age =input('age:')
        u = User(name,phone,seria,age)
        self.users.append(u)
    def view_users(self):
        count = 0
        for item in self.users:
            count+=1
            print(f"{count}. username: {item.username} phone:{item.phone} seria:{item.seria} is_active:{item.is_active}")
    def add_car(self):
        model = input('modul:')
        brand = input('brand:')
        seria = input('seria:')
        year = input('year:')
        u = Car(model, brand, year, seria)
        self.cars.append(u)

    def view_cars(self):
        count = 0
        for item in self.cars:
            count += 1
            print(f"{count}. username: {item.model} phone:{item.brand} seria:{item.seria} is_active:{item.is_active}")
    def view_order(self):
        count =0
        for item in self.orders:
            count+=1
            print((f"{count} user_id:{item.user_id} car_Id:{item.car_id} is_active:{item.is_active}"))
    def login(self):
        name = input("username: ")
        password = int(input("password: "))
        count=0
        for item in self.users:
            count+=1
            if item.username == name and item.password == password:
                return item, True
            else:
                if count==len(self.users):
                    return 0,False
park = Park('park1')
admin = User('admin', 123456, 1234, 12)
admin.is_admin = True
park.users.append(admin)
park.users.append(u1)
#
def taxi_manager(p:Park,u:User):
    while True:
        kod = input(" 1.edit \n 2. public cars \n break :")
        if kod=='1':
            u.edit()
        elif kod=='2':
            p.public_cars()
        else:
            break
def admin_manager(p:Park,u:User):
    while True:
        kod = input(" 1. add user\n 2. add car \n 3. view users \n 4. views cars \n 5. rent_car \n 6 .delete_rent \n 7.view_orders \n 8.break: ")
        if kod=='1':
            p.add_user()
        elif kod=='2':
            p.add_car()
        elif kod=='3':
            p.view_users()
        elif kod=='4':
            p.view_cars()
        elif kod=="5":
            p.rent_car()
        elif kod=="6":
            p.delete_rent()
        elif kod=="7":
            p.view_order()
        else:
            break
def park_manager(p: Park):
    item = p.login()
    if item[1]:
        if item[0].is_admin:
            admin_manager(p,item[0])
        else:
            taxi_manager(p,item[0])
    else:
        print("xato")

park_manager(park)