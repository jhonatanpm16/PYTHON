class Singleton():
    _isinstance = None
    
    def __new__(cls, *args, **kwargs):
        if not cls._isinstance:
            cls._isinstance = super().__new__(cls, *args, **kwargs)
        return cls._isinstance
    
s1 = Singleton()
s2 = Singleton()

print(s1 is s2)
