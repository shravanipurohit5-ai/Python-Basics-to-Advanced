name = "Shravani"
age = 20

print("My name is", name)
print("My age is", age)


##############data type##########
#list####
list=[1,"shravani",22.2,True]
print(type(list))
print(list[0])
print(list[2:3])
print(list[-1])
########append###########
number= [ 12,30,30]
number.append(30)
print(number)
##########pop######
number.pop()
print(number)
#########insert########
number.insert(3,"shravani")
print(number)
########remove#######
number.remove(12)
print(number)
########sort####3
number=[3,4,5,8,8]
number.sort()
print(number)
#########reverse()#
number.reverse()
print(number)
########clear####
number.clear()
print(number)
#######del#
number=[1,3,4]
#number.del()
#print(number)

###########tuple
tuple=("shravaa","mahesh")
print(tuple)
print(type(tuple))
########pop####
print(tuple[1])
#######slicing####
print(tuple[0:1])
#####indexing###
number=(10,20,30)
print(number.index(20))
########alow the duplicate value #
nmu=(12,20,20,30)
print(nmu)
#change the value##
#number[1]=10
#print(number)

##############dictionry#######
dic={"name": "xyz","Age":22,"Marks": 80}
print(dic)
print(type(dic))
print(dic["name"])
#######using fro loop ###########
dic={"name":"shrfva","Age":22}
for key in dic:
 print(key)
for value in dic.values():    
 print(value) 
#######items#######
for item in dic.items():
    print(item)
##############    




##########how to chck the upper case##########
text= "abc"
print(text.isupper())

#########
text = "XYZ"
print(text.isupper())
##########lowercase#####
text = "shrvanai"
print(text.islower())
########isdigite#####
text= "12344"
print(text.isdigit())
########isalpha#######
name="shravani"
print(name.isalpha())
######isalnum######
name = "shravani234"
print(name.isalnum())





name = input("Enter your name:")
print("name=",name,type(name))

#######len#####
name=len(name)
print(name)

########upper#######
name="java"
print(name.upper())
############lower#########
print(name.lower())
###########strip#####
name= "  shravani  "
print(name.strip())
#####Title####
txt= "i love python "
print(txt.title())
####capitaliezd########
txt = "i am proude of me"
print(txt.capitalize())
########replaces######
txt = "i am a student "
print(txt.replace("student","girle"))
##########split#####
txt = "i love you "
print(txt.split())
############ join######
txt =["shravani","mahesh","purohit"]
print("".join(txt))
############find##########
txt="shravani mahesh"
print(txt.find( "mahesh"))
##########index######
txt= "shravani mahesh"
print(txt.index("mahesh"))
###########startswith######
print(txt.startswith("shravani"))
#######endswith#########
print(txt.endswith("mahesh"))
########count#########
name="shravani"
print(name.count("sra"))
print(name.count("v"))

################
txt = "python"
print(txt.count("t"))
##########3
text = "banana"

print(text.count("a"))
##############
text = "banac"

print(text.count("a"))
############
name = "shravani"

print(name.count("n"))