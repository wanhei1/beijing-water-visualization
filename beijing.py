# 请在#####处完善一行代码

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

plt.rcParams["font.sans-serif"] = "SimHei"
plt.rcParams["axes.unicode_minus"] = False
df = pd.read_csv("2001-2017年北京市水资源情况信息.csv", encoding="gbk", engine="python")
df = df.T
df.columns = pd.Series([i.replace(" ", "") for i in list(df.iloc[0, :])])
# df.drop([u'项    目'], axis=0, inplace=True)  #删除第一行
df = df.iloc[1:, :]  # 删除第一行
d = {}
for i in list(df.columns):
    d[i] = "float"
df = df.astype(d)

# 数据预处理：替换缺失值
df[["再生水", "南水北调水"]] = df[["再生水", "南水北调水"]].fillna(0)

# 确定画布大小为12*12英寸,分辨率为100
fig = plt.figure(figsize=(12, 12), dpi=100)

# 添加第一幅子图:全年水资源量、地表水资源量、地下水资源量
ax1 = fig.add_subplot(2, 2, 1)
plt.title("全年水资源量折线图")
plt.xlabel("年份")
plt.ylabel("亿立方米")
plt.plot(df.index, df.iloc[:, 0], "r-")
plt.plot(df.index, df.iloc[:, 1], "g--")
plt.plot(df.index, df.iloc[:, 2], "b:")

# x轴刻度为年份，隔2年显示，45度斜显示
plt.xticks(
    range(0, len(df.index), 2),
    [str(year) for year in df.index[::2]],
    rotation=45,
)

# y轴刻度为0至40,相隔5
plt.yticks(range(0, 45, 5))

plt.legend(df.columns[0:3], loc="upper left")

# 添加第二幅子图:人均水资源（单位：立方米/人）
ax2 = fig.add_subplot(2, 2, 2)
plt.title("人均水资源量散点图")
plt.xlabel("年份")
plt.ylabel("立方米/人")

# 绘制散点图，绘制点的类型为circle('o'),颜色为蓝色
plt.scatter(df.index, df.iloc[:, 3], marker="o", c="blue")

# x轴刻度为年份，隔2年显示，45度斜显示
plt.xticks(
    range(0, len(df.index), 2),
    [str(year) for year in df.index[::2]],
    rotation=45,
)

# y轴刻度为100至200,相隔10
plt.yticks(range(100, 210, 10))

plt.legend(["人均水资源(立方米/人)"])

# 添加第三幅子图:2017年农业用水、工业用水、生活用水、生态环境用水饼图
ax3 = fig.add_subplot(2, 2, 3)
plt.title("2017年用水量饼图")

# 绘制饼图，设置饼图中各个饼之间的间距均为0.01，百分比显示格式为小数点后保留2位
plt.pie(
    df.iloc[-1, 10:14],
    explode=[0.01, 0.01, 0.01, 0.01],
    labels=df.columns[10:14],
    autopct="%.2f%%",
)

# 添加第四幅子图:2001-2017年万元地区生产总值耗水量（立方米）
ax4 = fig.add_subplot(2, 2, 4)
plt.title("2001-2017年万元地区生产总值耗水量箱线图")
plt.xlabel("万元地区生产总值耗水量(立方米)")

# 绘制箱型图，凹口的形式展现箱线图，用线的形式表示均值
plt.boxplot(df.iloc[:, -1], notch=True, meanline=True)

# 隐藏x轴刻度，只保留标签
plt.xticks([])

plt.tight_layout()
plt.savefig("2001-2017年北京市水资源情况信息1.png")
plt.show()
