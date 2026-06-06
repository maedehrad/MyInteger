class MyInteger:
    def __init__(self, value):
        self.__value = value


    @property
    def value(self):
        return self.__value

    @value.setter
    def value(self, meghdar):
        if meghdar > 2000:
            self.__value = meghdar
        else:
            print("not allowed")

    def __iter__(self):
        self.n = 0
        return self

    def __next__(self):

        if self.n < len(self.__value):
            result =  int(self.__value[self.n])
            self.n += 1
            return result

        else:
            raise StopIteration

    def __str__(self):
        return str(self.__value)

n = MyInteger(1021)

print(n)
n.value = 2001
print(n.value)

n = MyInteger(input("please enter a number: "))
print(n)
for i in n:
    print(i, type(i))