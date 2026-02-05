import matplotlib.pyplot as plt
from pathlib import Path
import warnings
from typing import Optional
import datetime

# ==================== 常量定义 ====================
CHINESE_FONTS = [
    # Windows 字体
    'Microsoft YaHei',  # 微软雅黑
    'SimHei',  # 黑体
    'SimSun',  # 宋体
    'NSimSun',  # 新宋体
    'FangSong',  # 仿宋
    'KaiTi',  # 楷体

    # macOS 字体
    'PingFang SC',  # 苹方简体
    'Hiragino Sans GB',  # 冬青黑体

    # Linux 字体
    'WenQuanYi Micro Hei',  # 文泉驿微米黑
    'Noto Sans CJK SC',  # 思源黑体

    # 通用字体（不支持中文，放在最后作为回退）
    'DejaVu Sans',  # 跨平台字体
    'Arial Unicode MS',  # Windows通用
    'Liberation Sans',  # Linux通用
    'sans-serif'  # 最后的安全回退
]

DEFAULT_PREFIX = "lfwfig"
DEFAULT_SUFFIX = "png"  # 不带"."


# ==================== 辅助函数 ====================
def _setup_fonts_config(chinese: bool = True, unicode_minus: bool = False, show_warnings: bool = False) -> None:
    """设置matplotlib字体的配置参数"""
    if chinese:
        plt.rcParams['font.sans-serif'] = CHINESE_FONTS

    if unicode_minus:
        plt.rcParams['axes.unicode_minus'] = True

    if not show_warnings:
        warnings.filterwarnings('ignore', category=UserWarning, module='matplotlib')


def _generate_timestamp_filename(prefix: str = DEFAULT_PREFIX, suffix: str = DEFAULT_SUFFIX) -> str:
    """生成带时间戳的文件名"""
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"{prefix}{timestamp}.{suffix}"


def _prepare_save_path(figname: Optional[str] = None, figpath: Optional[str | Path] = None) -> Path:
    """准备保存路径，确保目录存在，并处理文件扩展名"""
    # 生成文件名
    if figname is None or figname.strip() == "":
        figname = _generate_timestamp_filename()

    if figpath is None:
        save_dir = Path.cwd()  # 如果未指定目录，使用当前目录
    else:
        save_dir = Path(figpath)

    save_dir.mkdir(parents=True, exist_ok=True)  # 如果指定目录不存在，创建目录
    full_path = save_dir / figname  # 构建完整路径

    # 检查扩展名
    if not full_path.suffix:  # 如果是纯文件名没有扩展名
        full_path = full_path.with_suffix(f'.{DEFAULT_SUFFIX}')

    return full_path


def _save_figure(figure: Optional[plt.Figure], save_path: Path, **savefig_kwargs) -> bool:
    """保存图形到指定路径"""
    # noinspection PyBroadException
    try:
        if figure is not None:  # 如果提供了fig参数，使用它；否则使用当前图形
            figure.savefig(save_path, **savefig_kwargs)
        else:
            plt.savefig(save_path, **savefig_kwargs)

        return True
    except:
        return False


def _handle_plt_show(plt_show: bool) -> None:
    """处理是否显示图形"""
    if plt_show:
        plt.show()


# ==================== 主函数 ====================
def lfw_output_fig(
        figname: Optional[str] = None,
        figpath: str | Path | None = None,
        figure: plt.Figure | None = None,
        unicode_minus: bool = False,
        chinese: bool = True,
        show_warnings: bool = False,
        plt_show: bool = False,
        **savefig_kwargs
) -> None:
    """
    lfw图表输出专属函数：保存图表并可选择显示。
    1. 支持ascii负号显示
    2. 支持中文字体设置
    3. 自动创建不存在的目录
    4. 可选择是否调用plt.show()显示图形
    5. 如果不指定文件名，使用时间戳自动命名

    参数:
    figname (str, optional) : 文件名（如 'chart.png', 'plot.jpg'），默认为None（使用时间戳自动命名）
    figpath (str | Path, optional) : 保存目录路径（字符串或Path对象），默认为None（保存到当前目录）
    figure (matplotlib.figure.Figure, optional) : 要保存的图形对象，默认为None（使用当前图形）
    unicode_minus (bool) : 是否使用unicode负号，默认为False（即使用ascii负号）
    chinese (bool) : 是否应用中文字体支持，默认为True
    show_warnings (bool) : 是否显示警告，默认为False
    plt_show (bool) : 是否在保存后显示图形，默认为False
    **savefig_kwargs: 传递给plt.savefig的额外参数。
                      常用参数包括：
                    - dpi: 分辨率（默认值取决于matplotlib配置）
                    - bbox_inches: 边界框设置，如'tight'（推荐使用）
                    - pad_inches: 内边距（当bbox_inches='tight'时有效）
                    - transparent: 是否透明背景，默认为False
                    - facecolor/edgecolor: 图形背景/边框颜色
                    - format: 强制文件格式（通常根据figname自动推断）

    返回值:
        None:
        成功时print(f"lfw图表 {figname} 已保存到: {full_path}")；
        失败时print(f"lfw图表 {figname} 保存失败")。
    注意事项:
    1. 该函数最后处理plt.show()，以避免保存空白图像。
    2. 当需要在同一程序中保存多个图表时，建议为每个图表创建独立的Figure对象，
       避免在调用plt.show()后修改同一个图表导致的状态不一致问题。
       正确做法：
         fig1, ax1 = plt.subplots()
         # 配置fig1...
         lfw_output_fig(figname="fig1.png", figure=fig1)

         fig2, ax2 = plt.subplots()  # 创建新的图表
         # 配置fig2...
         lfw_output_fig(figname="fig2.png", figure=fig2)

       错误做法：
         fig, ax = plt.subplots()
         # 配置图表...
         lfw_output_fig(figname="fig1.png", figure=fig, plt_show=True)
         # 修改同一个图表对象...
         lfw_output_fig(figname="fig2.png", figure=fig)  # 可能保存空白图表

    3. 如果不提供figure参数，函数将保存当前活动的图形（plt.gcf()）。
    4. 时间戳格式为：lfwfigYYYYMMDD_HHMMSS.png
    """
    # 设置matplotlib配置
    _setup_fonts_config(chinese, unicode_minus, show_warnings)

    # 准备保存路径
    save_path = _prepare_save_path(figname, figpath)

    # 获取最终的文件名用于输出信息
    final_figname = save_path.name

    # 保存图形
    if _save_figure(figure, save_path, **savefig_kwargs):
        print(f"lfw图表 {final_figname} 已保存到: \n{save_path}")
    else:
        print(f"lfw图表 {final_figname} 保存失败")

    # 显示图像。这里的代码必须放在最后面，要不然会保存空白图片。这也是为啥我不给这个函数设计Return。
    if plt_show:
        _handle_plt_show(plt_show)


# ==================== 使用示例 ====================
if __name__ == "__main__":
    # 示例1: 保存中文图表（使用中文字体）
    fig1, ax1 = plt.subplots()
    ax1.plot([1, 2, 3], [4, 5, 6])
    ax1.set_xlabel('X轴')
    ax1.set_ylabel('Y轴')
    ax1.set_title('示例图表（中文）')
    lfw_output_fig(
        figname="chart_chinese.png",
        figpath=r"D:\Data\Python\lfwpythontools\lfwpythontools\output",
        chinese=True,
        unicode_minus=False,
        show_warnings=False,
        plt_show=True
    )

    # 示例2: 不指定文件名，使用时间戳自动命名 - 创建一个新的图表
    fig2, ax2 = plt.subplots()
    ax2.plot([1, 2, 3], [6, 5, 4])
    ax2.set_xlabel('X轴')
    ax2.set_ylabel('Y轴')
    ax2.set_title('自动命名示例')
    lfw_output_fig(
        figpath=r"D:\Data\Python\lfwpythontools\lfwpythontools\output",
        chinese=True,
        plt_show=False
    )
