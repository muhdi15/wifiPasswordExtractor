import os, subprocess as sub

def getWifiFiles():
    result= sub.run("netsh wlan export profile key=clear", shell=False,cwd=os.getcwd(),text=True,capture_output=True)
    print(f"Result : {result}")
    
def getWifiFilesName():
    files = sub.run(["ls"], shell=True,capture_output=True, cwd=os.getcwd(),text=True)
    data = str(files.stdout).splitlines()
    file_now = os.path.basename(__file__)
    output = []    
    for i in range(len(data)):
        if(data[i] != file_now):
            output.append(data[i])
    return output
        
def testing1():
    print()
    
def testing2():
    print()
    
def testing3():
    print()