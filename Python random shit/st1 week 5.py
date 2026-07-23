#functions 
#built in function (print, input, sum, len)
#user defined functions
#void type function, return type function 
def function_name()->None: 
    print("inert function name")
def add (a:int =0, b:int=0):
    return a+b
#result= add(1,1)
#print (result)

#recursion 
def factorial(n:int)->None:
    if n==0:
        #return 1 
        print(f"{n}*{n-1}")
    return n*factorial(n-1)
def main():
    print(factorial(3))

if __name__ == '__main__':
    main()

    