# plot_function

一个用于绘制一元函数曲线、二元函数曲面、隐函数（F(x,y)=0）以及混合绘图的简单 Python 工具脚本。

## 概述

`plot_function.py` 提供了统一的绘图接口 `plot()`，以及若干辅助函数：

- `plot_curve(func, ...)`：绘制一元函数 y = f(x) 的曲线。
- `plot_surface(func, ...)`：绘制二元函数 z = f(x, y) 的 3D 曲面。
- `plot_implicit(func, ...)`：绘制隐函数 F(x, y) = 0 的等高线（隐函数图）。
- `plot_combined(*items, ...)`：将多种曲线/隐函数混合绘制在同一张图上。

脚本在作为主程序运行时（`python plot_function.py`）会自动演示若干示例。

## 依赖

- Python 3.8+
- numpy
- matplotlib

安装依赖：

```bash
pip install numpy matplotlib
```

或者创建 `requirements.txt`：

```
numpy
matplotlib
```

然后运行：

```bash
pip install -r requirements.txt
```

## 使用示例

1) 直接运行示例（脚本中含有演示）：

```bash
python plot_function.py
```

2) 在其它脚本中导入并调用：

```python
from plot_function import plot
import numpy as np

# 绘制一元函数
plot(lambda x: np.sin(x) + 0.5*np.cos(2*x), x_range=(-10, 10), title="示例：sin+cos")

# 绘制二元曲面
plot(lambda x, y: np.sin(np.sqrt(x**2 + y**2)), x_range=(-5,5), y_range=(-5,5), title="示例曲面", cmap='plasma')

# 绘制隐函数
plot(lambda x, y: (x/3)**2 + (y/2)**2 - 1, x_range=(-4,4), y_range=(-3,3), implicit=True)
```

提示：脚本默认使用 `plt.show()` 显示图形。如果想保存图片，可在获得 `ax` 后调用：

```python
ax.figure.savefig('out.png', dpi=300)
```

## 参数说明（简要）

- `x_range`, `y_range`：绘图区间。
- `num_points`：采样点数量，影响分辨率与性能。
- `color`, `linewidth`, `linestyle`：绘图样式选项。
- `title`, `xlabel`, `ylabel`, `zlabel`：图表标签。
- `implicit`：当为 True 且传入二元函数时绘制隐函数等高线。

更多参数请查看文件头部函数签名与注释。

## 许可

本仓库完全开源，可自由使用。

## 联系

如有疑问请联系：Du_Yuewei@163.com