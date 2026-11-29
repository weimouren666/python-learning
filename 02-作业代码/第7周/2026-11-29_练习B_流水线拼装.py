def average(scores):
    return round(sum(scores) / len(scores),2)
with open("scores.txt","w",encoding="utf-8") as f:
    f.write("张伟,88,92,76\n")
    f.write("李娜,92,95,88\n")
    f.write("王强,76,84,90\n")
  
with open("scores.txt","r",encoding="utf-8") as f:
    for line in f:
        parts = line.strip().split(",")
        name = parts[0]
        scores = []
        for x in parts[1:]:
            scores.append(int(x))
        print(f"{name},平均分: {average(scores)}")  