class MyClass:
    __privateVar= 67
    def __privMeth(self):
        print("Im inside MyClass")
    def hello(self):
        print("Hi there, Private variable is : ", self.__privateVar)

object=MyClass()
object.hello()
#object.__privMeth()
print(object.__privateVar)        

