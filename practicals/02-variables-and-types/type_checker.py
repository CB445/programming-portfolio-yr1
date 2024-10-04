#!/usr/bin/env python 3

if __name__ == "__main__":

    var1 ="string"
    var2 =2
    var3 =2.4
    var4 =True
    var5 =[1,2,3,4,5]
    var6 =("hello", 1,2,3, 3.4)
    var7 =bytes("hello", encoding="utf-8")
    var8 ={1:"first name", 2:"lastname", "age":33}
    var9 =range(0,11)


    print (type(var1)) #str
    print (type(var2)) #in
    print (type(var3)) #float
    print (type(var4)) #bool
    print (type(var5)) #list
    print (type(var6)) #tuple
    print (type(var7)) #bytes
    print (type(var8)) #dict
    print (type(var9)) #range