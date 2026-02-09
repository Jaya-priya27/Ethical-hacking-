import socket 
domain= input("enter the domain:")
print (f"the ip adress of the domain{domain} is ", socket.gethostbyname(domain))