import numpy as np
import matplotlib.pyplot as plt
# 设置全局字体为 SimHei (黑体) 或其他中文字体
plt.rcParams['font.sans-serif'] = ['SimHei']  # 或 ['Microsoft YaHei'] 微软雅黑 等
plt.rcParams['axes.unicode_minus'] = False   # 解决负号 '-' 显示为方块的问题

def _set_axes_style(ax, title, xlabel, ylabel, grid, own_fig, is_3d=False, zlabel=None):
    """统一设置图表标题、标签、网格和图例"""
    ax.set_title(title, fontsize=14, fontweight='bold')
    ax.set_xlabel(xlabel, fontsize=12)
    ax.set_ylabel(ylabel, fontsize=12)
    
    if is_3d:
        if zlabel: ax.set_zlabel(zlabel, fontsize=12)
    else:
        if grid: ax.grid(True, alpha=0.3, linestyle='--')
        ax.axhline(0, color='k', linewidth=0.5)
        ax.axvline(0, color='k', linewidth=0.5)
        
    if ax.get_legend_handles_labels()[0]:
        ax.legend()
        
    if own_fig:
        plt.tight_layout()
        plt.show()

def plot_curve(func, x_range=(-10, 10), num_points=1000, title="一元函数曲线",
               xlabel="x", ylabel="y", color='b', linewidth=2, grid=True,
               ax=None, label=None, linestyle='-'):
    """绘制一元函数 y = f(x) 的曲线图"""
    funcs = func if isinstance(func, (list, tuple)) else [func]
    lbls = [label] if label and not isinstance(label, (list, tuple)) else (label or [])
    x = np.linspace(*x_range, num_points)

    own_fig = ax is None
    fig, ax = plt.subplots(figsize=(10, 6)) if own_fig else (ax.figure, ax)
    colors = plt.rcParams['axes.prop_cycle'].by_key()['color']

    for i, f in enumerate(funcs):
        c = color if len(funcs) == 1 else colors[i % len(colors)]
        lbl = lbls[i] if i < len(lbls) else (f'f{i+1}(x)' if len(funcs) > 1 else 'f(x)')
        try:
            ax.plot(x, f(x), color=c, linewidth=linewidth, linestyle=linestyle, label=lbl)
        except Exception as e:
            print(f"计算函数 {i+1} 时出错: {e}")

    _set_axes_style(ax, title, xlabel, ylabel, grid, own_fig)
    return ax

def plot_surface(func, x_range=(-5, 5), y_range=(-5, 5), num_points=100,
                 title="二元函数曲面", xlabel="x", ylabel="y", zlabel="z", cmap='viridis'):
    """绘制二元函数 z = f(x, y) 的 3D 曲面图"""
    X, Y = np.meshgrid(np.linspace(*x_range, num_points), np.linspace(*y_range, num_points))
    try:
        Z = func(X, Y)
    except Exception as e:
        return print(f"计算函数值时出错: {e}")

    fig = plt.figure(figsize=(12, 8))
    ax = fig.add_subplot(111, projection='3d')
    surf = ax.plot_surface(X, Y, Z, cmap=cmap, alpha=0.85, edgecolor='none', antialiased=True)
    fig.colorbar(surf, ax=ax, shrink=0.5, aspect=20, label=zlabel)
    
    _set_axes_style(ax, title, xlabel, ylabel, False, True, is_3d=True, zlabel=zlabel)
    return ax

def plot_implicit(func, x_range=(-5, 5), y_range=(-5, 5), num_points=400,
                  title="隐函数图像", xlabel="x", ylabel="y", grid=True, 
                  color='b', linewidth=1.5, linestyle='-', ax=None, 
                  label=None, fill=False, fill_alpha=0.3):
    """绘制隐函数 F(x, y) = 0 的图像"""
    funcs = func if isinstance(func, (list, tuple)) else [func]
    lbls = [label] if label and not isinstance(label, (list, tuple)) else (label or [])
    X, Y = np.meshgrid(np.linspace(*x_range, num_points), np.linspace(*y_range, num_points))

    own_fig = ax is None
    if own_fig:
        fig, ax = plt.subplots(figsize=(8, 8))
        ax.set_aspect('equal')
    colors = plt.rcParams['axes.prop_cycle'].by_key()['color']

    for i, f in enumerate(funcs):
        try:
            Z = f(X, Y)
        except Exception as e:
            print(f"计算隐函数 {i+1} 时出错: {e}")
            continue

        c = color if len(funcs) == 1 else colors[i % len(colors)]
        lbl = lbls[i] if i < len(lbls) else (f'F{i+1}(x,y)=0' if len(funcs) > 1 else None)

        ax.contour(X, Y, Z, levels=[0], colors=[c], linewidths=linewidth, linestyles=linestyle)
        if lbl: 
            ax.plot([], [], color=c, linewidth=linewidth, linestyle=linestyle, label=lbl)

        if fill and len(funcs) == 1:
            ax.contourf(X, Y, Z, levels=[-1e12, 0], colors=[c], alpha=fill_alpha)
            ax.contourf(X, Y, Z, levels=[0, 1e12], colors=['lightgray'], alpha=fill_alpha)

    _set_axes_style(ax, title, xlabel, ylabel, grid, own_fig)
    return ax

def plot_combined(*items, x_range=(-5, 5), y_range=(-5, 5),
                  title="混合函数图像", xlabel="x", ylabel="y", figsize=(10, 8), grid=True):
    """将多种曲线混合绘制在同一张图上"""
    fig, ax = plt.subplots(figsize=figsize)

    for item in items:
        tp, f = item.get('type', 'curve').lower(), item['func']
        kw = {k: item[k] for k in ('color', 'linewidth', 'linestyle', 'label', 'num_points') if k in item}
        
        if tp == 'curve':
            plot_curve(f, x_range=item.get('x_range', x_range), ax=ax, **kw)
        elif tp == 'implicit':
            plot_implicit(f, x_range=item.get('x_range', x_range), y_range=item.get('y_range', y_range), ax=ax, **kw)

    ax.set_aspect('auto')
    _set_axes_style(ax, title, xlabel, ylabel, grid, own_fig=True)
    return ax

def plot(func, x_range=(-10, 10), y_range=None, implicit=False, **kwargs):
    """统一绘图入口，根据参数自动选择绘图类型"""
    if isinstance(func, (list, tuple)) and func and all(isinstance(i, dict) and 'type' in i for i in func):
        return plot_combined(*func, x_range=x_range, y_range=(y_range or (-5, 5)), **kwargs)

    if y_range is None:
        plot_curve(func, x_range=x_range, **kwargs)
    elif implicit:
        plot_implicit(func, x_range=x_range, y_range=y_range, **kwargs)
    else:
        plot_surface(func, x_range=x_range, y_range=y_range, **kwargs)

if __name__ == "__main__":
    plot(lambda x: np.sin(x) + 0.5 * np.cos(2*x), x_range=(-10, 10),
         title="一元函数曲线:sin(x)+cos(2x)/2", xlabel="x", ylabel="f(x)", color='r')

    plot(lambda x, y: np.sin(np.sqrt(x**2 + y**2)), x_range=(-5, 5), y_range=(-5, 5),
         title="二元函数曲面:sin(√(x$^2$+y$^2)))", xlabel="x", ylabel="y", zlabel="z", cmap='plasma')

    plot(lambda x, y: (x/3)**2 + (y/2)**2 - 1, x_range=(-4, 4), y_range=(-3, 3),
         implicit=True, title="隐函数图像:(x/3)$^2$+(y/2)$^2$=1", xlabel="x", ylabel="y", color='g', linewidth=2)

    plot([
        {'type': 'curve',    'func': lambda x: x**2,           'label': 'y=x$^2$',   'color': '#2196F3'},
        {'type': 'curve',    'func': lambda x: 2*x + 1,        'label': 'y=2x+1', 'color': '#F44336'},
        {'type': 'implicit', 'func': lambda x, y: x**2 + y**2 - 4, 'label': 'x$^2$+y$^2$=4', 'color': '#4CAF50'},
        {'type': 'implicit', 'func': lambda x, y: x**2/4 + y**2/9 - 1, 'label': 'x$^2$/4+y$^2$/9=1', 'color': '#FF9800'},
    ], title="混合绘图", x_range=(-5, 5), y_range=(-5, 5))