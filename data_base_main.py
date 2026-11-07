import json

def json_read(path):
    with open(path) as file:
        read=json.load(file)
        return read
        
def json_write(path,data):
    with open(path,"w") as file:
        json.dump(data,file,indent=4,ensure_ascii=False)
        
