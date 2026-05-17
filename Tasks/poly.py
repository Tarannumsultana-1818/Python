def add(a,b=0,c=0):
    return a+b+c

print (add(2,3))




class bird:
    def sound(self):
        print("bird makes sound")

class parrot(bird):
    def sound(self):
        print("parrot talks")

b=bird()
p=parrot()

b.sound()
p.sound()



a=5+3
b=("Hi"+"There")
print(a)
print(b)


class bird:
    def fly(self):
        print("birds flies")
class aeroplane:
    def fly(self):
        print("aeroplane flies")

def start_flying(obj):
        obj.fly()

start_flying(bird())
start_flying(aeroplane())

