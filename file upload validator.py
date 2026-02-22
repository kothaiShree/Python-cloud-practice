files=[]
allowed=[]
rejected=[]
while(True):
    name=input("Enter file name (or 'Done' to stop):")
    if(name!="Done"):
        size=int(input("Enter file size(MB):"))
        files.append((name,size))
    else:
        break
if len(files)!=0:
    def check_file(name,size):
            is_valid=(name.endswith(".png") or name.endswith(".jpg") or name.endswith(".pdf"))
            if(size<100 and is_valid):
                allowed.append((name,size))
            else:
                rejected.append((name,size))
    for name, size in files:
        check_file(name,size)
    print("\n")
    print("=============== UPLOAD REPORT ===============")
    print("\n")
    print("✅ ALLOWED FILES:")
    i=1
    for name,size in allowed:
        print(i,".",name,"-",size,"MB")
        i=i+1
    print("\n")
    print("❌ REJECTED FILES:")
    i=1
    for name,size in rejected:
        is_valid=(name.endswith(".png") or name.endswith(".jpg") or name.endswith(".pdf"))
        if(size>100 and not is_valid):
            reason="Too large and invalid type"
        elif(size>=100):
            reason="Too large"
        else:
            reason="Invalid type"
        print(i,".",name,"-",size,"MB ->",reason)
        i=i+1
    print("\n")
    print("=============================================")
    print("\n")
    print("Total file:",len(files))
    print("Allowed:",len(allowed))
    print("Rejected:",len(rejected))
    print("\n")
    print("=============================================")
else:
    print("=============================================")
    print("\n")
    print("No files uploaded")
    print("\n")
    print("=============================================")




