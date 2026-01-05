# -*- coding: utf-8 -*-
import random
import time
#基础卡池设定
card_turple = ('武则天','嬴政','诸葛亮','宫本武藏','李白')
package = {}
#权重设置：[ssr,sr,s,a,b]
weight_list=[5,10,20,50,100]
#在weightlist的基础上创立第二个权重表
#表二中的第N个数，等于第原始权重表中前n个数之和
weight_compare=[5,15,35,85,185]

while 1:
    ## 接收用户的选择指令
    choice = int(input('''
    充值能让你变得更强！
    请选择指令：
    1. 抽卡
    2. 查看背包
    3. 离开
    '''))

    if choice == 1:
        #抽卡过程
        num=int(input("请输入抽卡次数："))
        for i in range(0,num):
            # 加入权重机率机制
            n=random.randint(1, weight_compare[-1])
            #从weight_compare[0]开始，从前往后依次与n进行比较
            for j in range(len(weight_compare)):
                if n > weight_compare[j]:
                    continue
                else :
                    break
            #比较结束的i即为抽中的卡的索引
            if card_turple[j] in package :
                package[card_turple[j]] += 1
            else :
                package[card_turple[j]] = 1
            #打印单轮抽卡结果
            print("你抽中的卡是:\t{}".format(card_turple[j]))            #单轮抽卡结束，等待0.3s进入下一轮
            time.sleep(0.3)


    elif choice == 2:
        #查看背包
        for key,val in package.items():
            print("{} -数量：  {}".format(key, val))

    elif choice == 3:
        break

    else:
        print("instruction invalid! \nPlease enter valid instruction: ")

