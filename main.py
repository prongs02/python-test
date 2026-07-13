name = input("请输入你的名字：")

if name.strip() == "":
    print("你还没有输入名字。")
else:
    print(f"你好，{name}！Python 环境已经配置成功。")