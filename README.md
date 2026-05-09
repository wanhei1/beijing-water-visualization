# 💧 北京水资源可视化

基于 Matplotlib 的北京水资源数据可视化分析（2001-2017），生成四合一图表仪表盘。

## 🎯 功能特性

- **折线图**：年度总水资源/地表水/地下水量变化趋势
- **散点图**：人均水资源量（m³/人）
- **饼图**：2017 年用水结构（农业/工业/生活/生态）
- **箱线图**：GDP 万元用水量分布
- **自动保存**：输出 PNG 图表

## 🔧 技术栈

| 技术 | 说明 |
|------|------|
| Matplotlib | 数据可视化 |
| Pandas | 数据处理 |
| NumPy | 数值计算 |

## 📁 项目结构

```
北京水资源可视化/
├── final_beijing_water.py      # 主脚本（四合一大图）
├── beijing.py                  # 基础版
├── beijing_water_complete.py   # 完整版
├── water_template_filled.py    # 模板填充版
└── check_columns.py            # 数据列检查
```

## 🚀 运行方式

```bash
pip install matplotlib pandas numpy
python final_beijing_water.py
```

输出 `beijing_water_dashboard.png` 四合一图表。
