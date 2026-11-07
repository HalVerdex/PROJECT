import data_base_main as jsn


def proverka(name,dct):
    if "users" not in dct:
        dct["users"]={}
    if name not in dct["users"]:
        dct["users"][name]={"log":[]}
        
        
def write_log(name,log):
    dct_log=jsn.json_read("log.json")
    proverka(name,dct_log)
    dct_log["users"][name]["log"].append(log)
    jsn.json_write("log.json",dct_log)