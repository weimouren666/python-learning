# -*- coding: utf-8 -*-
# 主项目 read_scores · 阶段4「写回 report.txt」收官版（主项目正式通关）
# 日期：2026-12-05 周六加课
#
# 【阶段4战果】学生自选路A（提前开门）：report门循环外开包住for，循环内N次写+循环外补冠军行。
#   引导三问全对（新文件不踩幽灵坑/每人一行冠军一行/str(avg)→升级为{avg:.2f}）。
# 【结构亮点】双with嵌套不同文件（report写/scores读）——幽灵坑前提"读写同一文件"已内化，
#   嵌套不再恐惧，缩进层级三层驾驭自如。
# 【验证】四扇门读回验证（with正规军写法），沙箱实跑与本地输出一字不差，report.txt落盘135字节。

def average(scores):
    return sum(scores) / len(scores)

with open("scores.txt","w",encoding="utf-8") as f:
    f.write("张伟,88,92,76\n李娜,92,95,88\n王强,45,66,90")

with open("report.txt","w",encoding="utf-8") as sf:
    with open("scores.txt","r",encoding="utf-8") as f:
        best_name, best_avg = "", 0

        for line in f:
            parts = line.strip().split(",")
            name = parts[0]
            scores = [int(x) for x in parts[1:]]
            avg = average(scores)

            sf.write(f"{name}的平均分为{avg:.2f}\n")

            if avg > best_avg:
                best_avg = avg
                best_name = name

    sf.write(f"平均分最高的学生是{best_name}，平均分为{best_avg:.2f}\n") 

#输出验证
with open("report.txt","r",encoding="utf-8") as s:
    print(s.read())
