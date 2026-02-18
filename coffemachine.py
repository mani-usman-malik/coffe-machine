MENU = [ {'name':'espresso',
          'water':50,
          'milk':30,
          'price':1.50},

         {'name':'latte',
          'water': 60,
          'milk': 40,
          'price': 1.60
          },
         {'name':'cappuccino',
          'water': 70,
          'milk': 30,
          'price': 1.70
          }]

Resources = [ {'water':100,
               'milk':100,
               'coffee':100}]

def order ():
    user_choice = input("please select any among three, espresso,latte,cappuccino").lower()
    if user_choice in['espresso','latte','cappuccino']:
        for resource in Resources:
            a = resource
            print(a)
            for item in MENU:
                if user_choice == item['name']:
                    print(item['name'],'water',item['water'],'milk',item['milk'])
                    if item['water'] <= resource['water'] and item['milk'] <= resource['milk']:
                     a =  resource['water'] -item['water']
                     b =  resource['milk'] - item ['milk']
                     resource['water'] = a
                     resource['milk'] = b
                     print(resource)
                    else:
                        print("resources are not enough! ")





order()







