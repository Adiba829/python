x = "global"

def outer():
    x = "enclosing"
    def inner():
        x = "local"
        print(x)   # sabse pehle local milega
    inner()

outer()
print(x)  # bahar ka global
