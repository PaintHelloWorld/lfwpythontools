# README - `lfwplt.py` 图表输出工具

## 📋 概述

`lfwplt.py` 是一个专为 Matplotlib 图表设计的智能输出工具，提供了一站式的图表保存解决方案。它解决了 Matplotlib 中文字体显示、文件命名、目录管理等问题，让图表输出变得简单可靠。

## ✨ 核心特性

### ✅ **开箱即用的中文字体支持**
- 自动检测系统字体，支持 Windows/macOS/Linux
- 内置多种常见中文字体（微软雅黑、苹方、思源黑体等）
- 可灵活开关中文支持

### ✅ **智能文件命名**
- 支持自定义文件名
- 自动生成带时间戳的文件名（格式：`lfwfigYYYYMMDD_HHMMSS.png`）
- 自动补充文件扩展名

### ✅ **智能目录管理**
- 自动创建不存在的目录
- 支持绝对路径和相对路径
- 可指定输出目录或使用当前目录

### ✅ **灵活的保存选项**
- 支持保存指定 Figure 对象
- 支持当前活动图表
- 支持多种文件格式（PNG、JPG、PDF、SVG 等）
- 支持所有 `plt.savefig()` 参数

### ✅ **错误处理与反馈**
- 清晰的成功/失败提示
- 详细的路径信息输出
- 静默模式可选（隐藏警告）

## 📦 安装要求

```bash
pip install matplotlib
```

## 🚀 快速开始

### 1. 基础用法

```python
import matplotlib.pyplot as plt
from lfwpythontools.lfwplt import lfw_output_fig

# 创建图表
plt.plot([1, 2, 3], [4, 5, 6])
plt.title("我的图表")
plt.xlabel("X轴")
plt.ylabel("Y轴")

# 保存图表（最简单的方式）
lfw_output_fig()
```

### 2. 指定文件名和路径

```python
lfw_output_fig(
    figname="my_chart.png",
    figpath=r"D:\Data\output\charts",
    chinese=True,
    plt_show=False
)
```

### 3. 使用自动命名

```python
# 自动生成带时间戳的文件名：lfwfig20231215_143022.png
lfw_output_fig(
    figpath="output/charts",
    bbox_inches='tight',
    dpi=300
)
```

## 📖 详细参数说明

### 必需参数
- 无（所有参数都有默认值）

### 可选参数

| 参数               | 类型       | 默认值 | 说明                                                   |
| ------------------ | ---------- | ------ | ------------------------------------------------------ |
| `figname`          | str        | None   | 文件名，如 `'chart.png'`。如未指定，使用时间戳自动命名 |
| `figpath`          | str/Path   | None   | 保存目录路径，如未指定使用当前目录                     |
| `figure`           | plt.Figure | None   | 要保存的图形对象，如未指定使用当前图形                 |
| `chinese`          | bool       | True   | 是否应用中文字体支持                                   |
| `unicode_minus`    | bool       | False  | 是否使用 Unicode 负号                                  |
| `show_warnings`    | bool       | False  | 是否显示警告信息                                       |
| `plt_show`         | bool       | False  | 保存后是否显示图形窗口                                 |
| `**savefig_kwargs` | dict       | {}     | 传递给 `plt.savefig()` 的额外参数                      |

### 常用的 savefig_kwargs

```python
lfw_output_fig(
    figname="chart.png",
    dpi=300,                    # 分辨率
    bbox_inches='tight',        # 紧凑边框（推荐）
    pad_inches=0.1,            # 内边距
    transparent=True,          # 透明背景
    facecolor='white',         # 背景颜色
    edgecolor='none',          # 边框颜色
    format='png'               # 强制文件格式
)
```

## 💡 使用示例

### 示例 1：保存多个独立图表

```python
import matplotlib.pyplot as plt
import numpy as np
from lfwpythontools.lfwplt import lfw_output_fig

# 图表1：线图
fig1, ax1 = plt.subplots(figsize=(10, 6))
x = np.linspace(0, 10, 100)
ax1.plot(x, np.sin(x), label='正弦波')
ax1.plot(x, np.cos(x), label='余弦波')
ax1.set_title("三角函数对比")
ax1.legend()

lfw_output_fig(
    figname="trig_functions.png",
    figpath="output",
    figure=fig1,
    bbox_inches='tight'
)

# 图表2：散点图
fig2, ax2 = plt.subplots()
ax2.scatter(np.random.randn(100), np.random.randn(100))
ax2.set_title("随机散点图")

lfw_output_fig(
    figname="scatter_plot.jpg",
    figpath="output",
    figure=fig2,
    dpi=150
)
```

### 示例 2：批量处理图表

```python
def create_and_save_charts():
    """批量创建和保存图表"""
    chart_types = ['line', 'bar', 'scatter', 'histogram']
    
    for chart_type in chart_types:
        fig, ax = plt.subplots()
        
        if chart_type == 'line':
            ax.plot([1, 2, 3, 4], [1, 4, 9, 16])
            ax.set_title("线图示例")
        elif chart_type == 'bar':
            ax.bar(['A', 'B', 'C', 'D'], [10, 20, 15, 25])
            ax.set_title("柱状图示例")
        # ... 其他图表类型
        
        # 自动保存
        lfw_output_fig(
            figname=f"{chart_type}_chart.png",
            figpath="output/batch_charts",
            figure=fig,
            plt_show=False
        )
        
        plt.close(fig)  # 关闭图表释放内存
```

### 示例 3：生成报告图表

```python
def generate_report_charts(data, output_dir):
    """生成报告所需的所有图表"""
    
    # 1. 趋势图
    fig1, ax1 = plt.subplots(figsize=(12, 6))
    ax1.plot(data['date'], data['value'], 'b-o')
    ax1.set_title("数据趋势分析", fontsize=16)
    ax1.set_xlabel("日期")
    ax1.set_ylabel("数值")
    ax1.grid(True, alpha=0.3)
    
    lfw_output_fig(
        figname="trend_analysis.pdf",  # 使用PDF保证印刷质量
        figpath=output_dir,
        figure=fig1,
        dpi=300,
        bbox_inches='tight'
    )
    
    # 2. 分布图
    fig2, (ax2, ax3) = plt.subplots(1, 2, figsize=(14, 6))
    
    ax2.hist(data['value'], bins=20, edgecolor='black', alpha=0.7)
    ax2.set_title("数值分布直方图")
    
    ax3.boxplot(data['value'])
    ax3.set_title("数值箱线图")
    
    lfw_output_fig(
        figname="distribution_analysis.png",
        figpath=output_dir,
        figure=fig2,
        bbox_inches='tight'
    )
```

## ⚠️ 重要注意事项

### 1. **多图表保存的正确做法**

✅ **正确** - 为每个图表创建独立的 Figure：

```python
# 图表1
fig1, ax1 = plt.subplots()
# ... 配置图表1
lfw_output_fig(figname="fig1.png", figure=fig1)

# 图表2 - 创建新的Figure
fig2, ax2 = plt.subplots()
# ... 配置图表2
lfw_output_fig(figname="fig2.png", figure=fig2)
```

❌ **错误** - 重复使用同一个 Figure：

```python
fig, ax = plt.subplots()
# ... 配置图表
lfw_output_fig(figname="fig1.png", figure=fig, plt_show=True)
# ... 修改同一个图表
lfw_output_fig(figname="fig2.png", figure=fig)  # 可能保存空白图表！
```

### 2. **plt.show() 的位置**

- 函数内部最后才调用 `plt.show()`，确保先保存再显示
- 如果需要显示图表，设置 `plt_show=True`
- 批量处理时建议设为 `False`

### 3. **字体回退机制**

如果指定中文字体不可用，会自动回退到系统安全字体，确保图表能正常保存。

## 🔧 高级配置

### 自定义字体列表

如需添加自定义字体，可以修改源代码中的 `CHINESE_FONTS` 列表：

```python
CHINESE_FONTS = [
    'Microsoft YaHei',      # Windows 微软雅黑
    'PingFang SC',         # macOS 苹方
    'WenQuanYi Micro Hei', # Linux 文泉驿
    'Your-Custom-Font',    # 添加你的自定义字体
    # ... 其他字体
]
```

### 默认配置修改

可以修改以下常量来调整默认行为：

```python
DEFAULT_PREFIX = "lfwfig"    # 默认文件名前缀
DEFAULT_SUFFIX = "png"       # 默认文件扩展名
```

## 📊 支持的字体列表

| 平台    | 字体                                  | 备注                 |
| ------- | ------------------------------------- | -------------------- |
| Windows | Microsoft YaHei, SimHei, SimSun       | 微软雅黑、黑体、宋体 |
| macOS   | PingFang SC, Hiragino Sans GB         | 苹方、冬青黑体       |
| Linux   | WenQuanYi Micro Hei, Noto Sans CJK SC | 文泉驿、思源黑体     |
| 通用    | DejaVu Sans, Arial Unicode MS         | 跨平台字体           |

## 🐛 常见问题

### Q1: 为什么保存的图片是空白的？
A: 可能的原因：
- 在调用 `plt.show()` 之后才保存
- 重复使用了已关闭的 Figure 对象
- 确保在保存之前已完成图表绘制

### Q2: 中文显示为方框？
A: 确保：
- 设置了 `chinese=True`（默认）
- 系统安装了相应中文字体
- 或者尝试使用 `show_warnings=True` 查看字体警告

### Q3: 如何保存为其他格式？
A: 通过文件扩展名指定，或使用 `format` 参数：
```python
lfw_output_fig(figname="chart.pdf")      # PDF 格式
lfw_output_fig(figname="chart.jpg", dpi=300)  # JPG 格式
lfw_output_fig(figname="chart.svg")      # SVG 矢量格式
```

### Q4: 如何设置图表尺寸？
A: 在创建 Figure 时设置：
```python
fig, ax = plt.subplots(figsize=(12, 8))  # 12英寸宽，8英寸高
```

## 📄 许可证

本项目采用 MIT 许可证。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request 来改进这个工具！

## 📞 支持

如有问题或建议，请通过以下方式联系：
- 提交 GitHub Issue
- 发送邮件至：lfwchemistry520@163.com

---

**让数据可视化变得更简单！** 🎨