# 请在#####处完善一行代码

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
plt.rcParams["font.sans-serif"] = "SimHei"
plt.rcParams["axes.unicode_minus"] = False

df_water = pd.read_csv('2001-2017年北京市水资源情况信息.csv', engine="python", encoding='gbk')
df_water = df_water.T
df_water.columns = pd.Series([i.replace(" ","") for i in list(df_water.iloc[0,:])])
#df_water.drop([u'项    目'], axis=0, inplace=True)  #删除第一行
df_water = df_water.iloc[1:,:]                       #删除第一行
d = {}
for i in list(df_water.columns):
    d[i]= "float"
df_water = df_water.astype(d)

# 替换缺失值
df_water = df_water.fillna(0)

# 确定画布大小为12*12英寸,分辨率为100
fig = plt.figure(figsize=(12, 12), dpi=100)
 
#添加第一幅子图:全年水资源量、地表水资源量、地下水资源量
ax1 = plt.subplot(2, 2, 1)
plt.title("全年水资源量折线图")
plt.xlabel("年份")
plt.ylabel("亿立方米")
plt.plot(df_water.index, df_water.iloc[:,0], 'r-')
plt.plot(df_water.index, df_water.iloc[:,1], 'g--')
plt.plot(df_water.index, df_water.iloc[:,2], 'b:')
# x轴刻度为年份，隔2年显示，45度斜显示
plt.xticks(df_water.index[::2], rotation=45)
# y轴刻度为0至40,相隔5
plt.yticks(range(0, 45, 5))
plt.legend(df_water.columns[0:3])

#添加第二幅子图:人均水资源（单位：立方米/人）
ax2 = plt.subplot(2, 2, 2)
plt.title("人均水资源量散点图")
plt.xlabel("年份")
plt.ylabel("立方米/人")
# 绘制散点图，绘制点的类型为circle('o'),颜色为蓝色
plt.scatter(df_water.index, df_water.iloc[:,3], marker='o', color='blue')
# x轴刻度为年份，隔2年显示，45度斜显示
plt.xticks(df_water.index[::2], rotation=45)
# y轴刻度为100至200,相隔10
plt.yticks(range(100, 210, 10))
plt.legend(["人均水资源(立方米/人)"])

#添加第三幅子图:2017年农业用水、工业用水、生活用水、生态环境用水饼图
ax3 = plt.subplot(2, 2, 3)
plt.title("2017年用水量饼图")
# 绘制饼图，设置饼图中各个饼之间的间距均为0.01，百分比显示格式为小数点后保留2位
water_usage_2017 = [df_water.loc['2017', '农业用水'], 
                   df_water.loc['2017', '工业用水'], 
                   df_water.loc['2017', '生活用水'], 
                   df_water.loc['2017', '生态环境用水']]
labels = ['农业用水', '工业用水', '生活用水', '生态环境用水']
plt.pie(water_usage_2017, labels=labels, explode=[0.01, 0.01, 0.01, 0.01], autopct='%.2f%%')

#添加第四幅子图:2001-2017年万元地区生产总值耗水量（立方米）
ax4 = plt.subplot(2, 2, 4)
plt.title("2001-2017年万元地区生产总值耗水量箱线图")
# 绘制箱型图，凹口的形式展现箱线图，用线的形式表示均值
plt.boxplot(df_water.iloc[:, -1], notch=True, showmeans=True, meanline=True)

plt.tight_layout()
plt.savefig("2001-2017年北京市水资源情况信息1.png")
plt.show()
