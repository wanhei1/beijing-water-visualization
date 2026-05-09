import pandas as pd

# 读取数据
df = pd.read_csv('2001-2017年北京市水资源情况信息.csv', encoding='gbk')
df = df.T
df.columns = pd.Series([i.replace(' ','') for i in list(df.iloc[0,:])])
df = df.iloc[1:,:]

print('所有列名:')
for i, col in enumerate(df.columns):
    print(f'{i}: "{col}"')

# 查找包含'水'的列名
print('\n包含"水"的列名:')
for i, col in enumerate(df.columns):
    if '水' in col:
        print(f'{i}: "{col}"')
