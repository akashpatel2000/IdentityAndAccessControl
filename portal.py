#Akash Patel
#Netid: ahp79

from struct import unpack
from copy import copy
import random
import queue
import argparse
import sys
from sys import argv

def addUser(username,password):
    file = open("users.txt", "a+")
    file.write(username + "," + password + "\n")
    file.close()


def findUserInUsers (username):
    try:
        f = open("users.txt", 'r')
    except IOError:
        f = open("users.txt", 'w+')
        f.close()

    with open("users.txt", "r+") as file:
        data = file.readlines()
        onLine = 0

        for line in data:
            word =  line.split(",")
            onLine = onLine+1

            if (username == word[0]):
                file.close()

                return onLine

        return -1


def checkPassword(username,password):

    file = open("users.txt", "r")
    lines = file.readlines()
    word =  (lines[findUserInUsers(username)-1]).split(",")

    if (password == word[1].rstrip()):
        return 'true'

    else:
        return 'false'


def findDomain (domainName):

    try:
        f = open("domains.txt", 'r')

    except IOError:
        f = open("domains.txt", 'w+')
        f.close()

    with open("domains.txt", "r+") as file:
        data = file.readlines()
        onLine = 0

        for line in data:
            word =  line.split(";")
            onLine = onLine+1

            if (domainName == word[0]):
                file.close()

                return onLine

        return -1


def addDomain(domainName):

    file = open("domains.txt", "a+")
    file.write(domainName + ";" + "\n")
    file.close()


def userToDomain(username,domain,numberOfDomain):

    with open("domains.txt","r") as f:
        lines = f.readlines()
        lines[numberOfDomain-1]
        line = lines[numberOfDomain-1].rstrip()
        domainToUser = line.split(";")
        users = domainToUser[1].split(",")

        totalUsers = len(users)
        setExists = 'false'
        for c in range(totalUsers):

            if (users[c] == username):
                setExists = 'true'
                print("Error: user is already in the domain")

        if (setExists == 'false'):
            lines[numberOfDomain-1] = line.strip()+ "," + username + "\n"

            with open("domains.txt", "w") as f:

                for line in lines:
                    f.write(line)
            print("success")
            f.close()


def DomainInfo(domainAtLine):

    f = open("domains.txt", "r+")
    lines = f.readlines()
    line = lines[domainAtLine-1]
    domainToUser = line.split(";")
    users = domainToUser[1].split(",")

    for c in range(1,len(users)):
        print(users[c])


def findUser(username):

    try:
        f = open("domains.txt", 'r')

    except IOError:
        f = open("domains.txt", 'w+')
        f.close()

    f = open("domains.txt", "r+")
    data = f.readlines()
    userInDomains = ''

    for line in data:
        line = line.rstrip()
        word =  line.split(";")
        domain = word[0]
        users = word[1].split(",")

        for x in range (1,len(users)):

            if (username == users[x]):
                userInDomains = userInDomains + "," + domain

    f.close()

    return userInDomains


def findType (typeName):

    try:
        f = open("types.txt", 'r')

    except IOError:
        f = open("types.txt", 'w+')
        f.close()

    with open("types.txt", "r+") as file:
        data = file.readlines()
        onLine = 0

        for line in data:
            word =  line.split(";")
            onLine = onLine+1

            if (typeName == word[0]):
                file.close()

                return onLine

        return -1


def addType(typeName):

    file = open("types.txt", "a+")
    file.write(typeName + ";" + "\n")
    file.close()


def objectToType(objectname,type,numberOfType):

    with open("types.txt","r") as f:
        lines = f.readlines()
        lines[numberOfType-1]
        line = lines[numberOfType-1].rstrip()
        objectToType = line.split(";")
        objects = objectToType[1].split(",")

        totalObjects = len(objects)
        setExists = 'false'
        for c in range(totalObjects):

            if (objects[c] == objectname):
                setExists = 'true'
                print("Error: object is already in the type")

        if (setExists == 'false'):
            lines[numberOfType-1] = line.strip()+ "," + objectname + "\n"

            with open("types.txt", "w") as f:

                for line in lines:
                    f.write(line)

            print("success")
            f.close()


def typeInfo(TypeAtLine):

    f = open("types.txt", "r+")
    lines = f.readlines()
    line = lines[TypeAtLine-1]
    objectToType = line.split(";")
    objects = objectToType[1].split(",")

    for c in range(1,len(objects)):
        print(objects[c])


def findObject(object):

    try:
        f = open("types.txt", 'r')

    except IOError:
        f = open("types.txt", 'w+')
        f.close()

    f = open("types.txt", "r+")
    data = f.readlines()
    objectInTypes = ''

    for line in data:
        line = line.rstrip()
        word =  line.split(";")
        type = word[0]
        objects = word[1].split(",")

        for x in range (1,len(objects)):
            if (object == objects[x]):
                objectInTypes = objectInTypes + "," + type

    f.close()

    return objectInTypes


def findPermission (operation, domain, type):

    try:
        f = open("permissions.txt", 'r')

    except IOError:
        f = open("permissions.txt", 'w+')
        f.close()

    with open("permissions.txt", "r+") as file:
        data = file.readlines()
        onLine = 0

        for line in data:
            line = line.rstrip()
            word = line.split(",")
            onLine = onLine+1

            if (operation == word[0] and domain == word[1] and type == word[2]):
                file.close()

                return onLine

        return -1


def addPermission(operation, domain, type):

    file = open("permissions.txt", "a+")
    file.write(operation + "," + domain + "," + type + "\n")
    file.close()



totalArguments = len(sys.argv)
if (totalArguments < 3):
    print("invalid number of arguments")

else:
    function = argv[1]


    if (function == 'AddUser'):

        if (totalArguments == 4 and argv[2] == '' ):
            print("Error: username missing")

        elif (totalArguments == 4 and findUserInUsers(argv[2]) != -1):
            print("Error: user exists")

        elif (totalArguments != 4):
            print("Error: too many or too less arguments" + "\n" + "command: python3 portal.py AddUser username password")

        else:
            addUser(argv[2],argv[3])
            print("Success")


    elif (function == 'Authenticate'):

        if (totalArguments == 4 and argv[2] != '' ):

            if(findUserInUsers(argv[2]) == -1):
                print("Error: no such user")

            elif(checkPassword(argv[2],argv[3]) == 'true'):
                print("success")

            elif(checkPassword(argv[2],argv[3]) == 'false'):
                print("Error: bad password")

        elif (totalArguments == 4 and argv[2] != '' ):
            print("Error: username must not be empty")

        else:
            print("Error: too many or too less arguments" + "\n" + "command: python3 portal.py Authenticate username password")


    elif (function == 'SetDomain'):

        if (totalArguments == 4 and argv[2] != '' and argv[3] != ''):

            if(findUserInUsers(argv[2]) == -1):
                print("Error: no such user")

            elif(findDomain(argv[3]) == -1):
                addDomain(argv[3])
                numberOfDomain = findDomain(argv[3])
                userToDomain(argv[2],argv[3],numberOfDomain)


            else:
                numberOfDomain = findDomain(argv[3])
                userToDomain(argv[2],argv[3],numberOfDomain)


        elif(totalArguments == 4 and argv[2] == ''):
            print("Error: missing user")

        elif(totalArguments == 4 and argv[3] == ''):
            print("Error: missing domain")

        else:
            print("Error: too many or too less arguments" + "\n" + "command: python3 portal.py SetDomain username domain_name")


    elif (function == 'DomainInfo'):

        if(totalArguments == 3 and argv[2] == ''):
            print("Error: missing domain")

        elif(totalArguments == 3 and findDomain(argv[2]) == -1):
            print("Error: domain does not exist")

        elif (totalArguments == 3 and findDomain(argv[2]) != -1):
            DomainInfo(findDomain(argv[2]))

        else:
            print("Error: too many or too less arguments" + "\n" + "command: python3 portal.py DomainInfo domain_name")


    elif (function == 'SetType'):

        if (totalArguments == 4 and argv[2] != '' and argv[3] != ''):

            if(findType(argv[3]) == -1):
                addType(argv[3])
                numberOfType = findType(argv[3])
                objectToType(argv[2],argv[3],numberOfType)

            else:
                numberOfType = findType(argv[3])
                objectToType(argv[2],argv[3],numberOfType)

        elif(totalArguments == 4 and argv[2] == ''):
            print("Error: missing object")

        elif(totalArguments == 4 and argv[3] == ''):
            print("Error: missing type")

        else:
            print("Error: too many or too less arguments" + "\n" + "command: python3 portal.py SetType object_name type_name")


    elif (function == 'TypeInfo'):

        if(totalArguments == 3 and findType(argv[2]) == -1):
            print("Error: type does not exist")

        elif(totalArguments == 3 and argv[2] == ''):
            print("Error: missing type")

        elif (totalArguments == 3 and findType(argv[2]) != -1):
            typeInfo(findType(argv[2]))

        else:
            print("Error: too many or too less arguments" + "\n" + "command: python3 portal.py TypeInfo type_name")


    elif (function == 'AddAccess'):

        if(totalArguments == 5 and (argv[2]) == ''):
            print("Error: missing operation")

        elif(totalArguments == 5 and argv[3] == ''):
            print("Error: missing domain")

        elif(totalArguments == 5 and argv[4] == ''):
            print("Error: missing type")

        elif ((totalArguments == 5) and (argv[2] != '') and (findDomain(argv[3]) != -1) and (findType(argv[4]) != -1 )):

            if(findPermission(argv[2],argv[3],argv[4]) != -1):
                print("operation in already added")

            else:
                addPermission(argv[2],argv[3],argv[4])
                print("success")

        elif ((totalArguments == 5) and (argv[2] != '') and (findDomain(argv[3]) == -1) and (findType(argv[4]) != -1 )):
            addDomain(argv[3])
            addPermission(argv[2],argv[3],argv[4])
            print("success")

        elif ((totalArguments == 5) and (argv[2] != '') and (findDomain(argv[3]) != -1) and (findType(argv[4]) == -1 )):
            addType(argv[4])
            addPermission(argv[2],argv[3],argv[4])
            print("success")

        elif ((totalArguments == 5) and (argv[2] != '') and (findDomain(argv[3]) == -1) and (findType(argv[4]) == -1 )):
            addDomain(argv[3])
            addType(argv[4])
            addPermission(argv[2],argv[3],argv[4])
            print("success")

        else:
            print("Error: too many or too less arguments" + "\n" + "command: python3 portal.py AddAccess operation domain_name type_name")


    elif (function == 'CanAccess'):

        if ((totalArguments == 5) and (argv[2] != '') and (findUser(argv[3]) != 'false') and (findObject(argv[4]) != 'false')):
            userInDomains = findUser(argv[3])
            objectInTypes = findObject(argv[4])
            domains = userInDomains.split(",")
            types = objectInTypes.split(",")
            access = 'denied'

            for x in range(1,len(domains)):

                for y in range(1,len(types)):

                    if(findPermission(argv[2],domains[x],types[y]) != -1):
                        access = 'granted'

            if (access == 'granted'):
                print("success")

            elif (access == 'denied'):
                print("Error: access denied")


        elif(totalArguments == 5 and findType(argv[2]) == ''):
            print("Error: missing operation")

        elif(totalArguments == 5 and argv[3] == ''):
            print("Error: missing user")

        elif(totalArguments == 5 and argv[4] == ''):
            print("Error: missing object")


    else:
        print("Invalid command" + "\n" + "valid commands are: " )
        print("python3 portal.py AddUser username password" )
        print("python3 portal.py Authenticate username password" )
        print("python3 portal.py SetDomain user domain_name" )
        print("python3 portal.py DomainInfo domain_name" )
        print("python3 portal.py SetType object type_name" )
        print("python3 portal.py TypeInfo type_name" )
        print("python3 portal.py AddAccess operation domain_name type_name" )
        print("python3 portal.py CanAccess operation user object")
