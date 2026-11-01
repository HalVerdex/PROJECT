import json

def json_read():
    with open("data_base.json") as file:
        read=json.load(file)
        return read
        
def json_write(data):
    with open("data_base.json","w") as file:
        json.dump(data,file)
        
# a=json_read()
# a["user"]=
# for i in a:
#     print(a[i])