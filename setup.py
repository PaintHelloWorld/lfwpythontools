from setuptools import setup, find_packages
import os

setup(
    name="lfwpythontools",           # 包名，在pip list中显示
    version="0.1.0",                # 版本号
    author="Fangwei Liu",              # 作者名
    author_email="lfwchemistry520@163.com",
    description="个人Python工具库",
    long_description=open('README.md', encoding='utf-8').read() if os.path.exists('README.md') else "",
    long_description_content_type="text/markdown",
    packages=find_packages(),       # 自动发现包
    classifiers=[                   # 分类信息（可选）
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
    ],
    python_requires='>=3.12',        # Python版本要求
)