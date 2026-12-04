# -*- coding: utf-8 -*-
# 主项目 read_scores.py · 阶段3「打擂台」通关版
# 日期：2026-12-05 周六加课（原排周四，因学生状态调整压缩至周末）
#
# 【阶段3战果】打擂台三步定式全对：立擂主with内/for外（归零1次）→ 挑战紧跟统计（for内）
#   → 宣布with外（1次）。挪错实验：best初始化挪进循环 → 输出"王强67.00"=最后上台的赢，
#   亲手复现11-22测验第7题92的同款坑，焊死"1次还是N次"。
# 【自学知识点】f-string 格式化后缀 {avg:.2f}（转str+留2位+接文本，三合一）——学生无师自通
# 【新内化】列表推导式 [int(x) for x in parts[1:]] 从"能看懂敢抄"升级为主动使用

def average(scores):
    return sum(scores) / len(scores)

with open("scores.txt","w",encoding="utf-8") as f:
    f.write("张伟,88,92,76\n李娜,92,95,88\n王强,45,66,90")

with open("scores.txt","r",encoding="utf-8") as f:
    best_name, best_avg = "", 0

    for line in f:
        parts = line.strip().split(",")
        name = parts[0]
        scores = [int(x) for x in parts[1:]]
        avg = average(scores)

        if avg > best_avg:
            best_avg = avg
            best_name = name

print(f"平均分最高的学生是{best_name}，平均分为{best_avg:.2f}")
