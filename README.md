# IJNMF 最终投稿版 LaTeX

本文件夹用于 GitHub 保存和跨电脑迁移，只包含生成最新论文所需的源文件及素材。

主稿为 `01_Main_Manuscript_IJNMF.tex`，对应 2026-11-18 修订后的 21 页投稿版。论文正文及图片保持该版本内容；此前约定由作者手动修改的图片未在此次整理中改动。

## 编译

在另一台电脑安装完整的 TeX Live（Windows 也可使用完整的 MiKTeX），使用 **pdfLaTeX + BibTeX**。Windows 上使用 `latexmk` 时还需可用的 Perl 环境。

在本文件夹中运行：

```sh
latexmk -pdf -interaction=nonstopmode -halt-on-error -outdir=build 01_Main_Manuscript_IJNMF.tex
```

输出为 `build/01_Main_Manuscript_IJNMF.pdf`。本包整理时已在项目目录之外使用 TeX Live 2026 完成独立编译，得到 21 页，无未解析交叉引用或文献。

如果不使用 `latexmk`，也可依次运行：

```sh
pdflatex -interaction=nonstopmode -halt-on-error 01_Main_Manuscript_IJNMF.tex
bibtex 01_Main_Manuscript_IJNMF
pdflatex -interaction=nonstopmode -halt-on-error 01_Main_Manuscript_IJNMF.tex
pdflatex -interaction=nonstopmode -halt-on-error 01_Main_Manuscript_IJNMF.tex
```

## 文件

| 文件 | 用途 |
| --- | --- |
| `01_Main_Manuscript_IJNMF.tex` | 唯一主稿入口 |
| `references.bib` | 文献数据库 |
| `wileyNJD-AMA.bst` | 已修正文献格式的 BibTeX 样式 |
| `WileyNJDv5.cls` | 期刊模板类文件 |
| `NJDnatbib.sty`、`lettersp.sty` | 模板专用依赖；`lettersp.sty` 文件名已与类文件调用的大小写一致 |
| `amssymb.sty` | 沿用原模板的定制符号包 |
| `figs/` | 主稿实际引用的 22 个 PDF 素材，保持相对路径 |

其余标准宏包和字体由 TeX 发行版提供。无需复制原项目的字体目录、参考论文 PDF 或绘图软件工程。

## 上传 GitHub

将**本文件夹内部的全部内容**作为仓库根目录上传，包含隐藏文件 `.gitignore`，并保持 `figs/` 的目录层级。

文件夹不包含生成的整篇论文 PDF、旧版本、备份、审稿记录或编译缓存。`.bbl` 由 BibTeX 从数据库重新生成。`.gitignore` 已排除编译产物，同时保留 `figs/` 中的全部 PDF 素材。
