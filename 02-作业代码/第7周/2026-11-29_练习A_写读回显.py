with open("demo.txt","w",encoding="utf-8") as f:
    f.write("我正在尝试写读回显\n")
    f.write("这是第二行\n")
    
with open("demo.txt","r",encoding="utf-8") as f:
    print(f.read())   