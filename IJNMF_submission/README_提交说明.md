# IJNMF 投稿文件说明

期刊：International Journal for Numerical Methods in Fluids  
稿件类型：Research Article

## 上传文件

`upload_ready` 文件夹现已整理为投稿系统要求的四个文件：

1. **Main Manuscript（LaTeX 压缩包）**  
   `upload_ready/01_Main_Manuscript_IJNMF_LaTeX.zip`
2. **Graphical Abstract Image**  
   `upload_ready/02_Graphical_Abstract_Image.pdf`
3. **Graphical Abstract Text**  
   `upload_ready/03_Graphical_Abstract_Text.docx`
4. **Author's Novelty File**  
   `upload_ready/04_Authors_Novelty_File.docx`

主稿栏目只上传第 1 个 LaTeX ZIP，不要再同时上传主稿 PDF。

## LaTeX 源文件

`source` 文件夹保存了可独立编译的完整源文件，包括：

- `01_Main_Manuscript_IJNMF.tex`
- `01_Main_Manuscript_IJNMF.bbl`
- `references.bib`
- Wiley 类文件、参考文献样式及必要的 `.sty` 文件
- 主稿实际使用的 `figs` 图片目录
- 独立编译生成的 `01_Main_Manuscript_IJNMF.pdf`

编译顺序可使用：

```text
pdflatex 01_Main_Manuscript_IJNMF.tex
bibtex 01_Main_Manuscript_IJNMF
pdflatex 01_Main_Manuscript_IJNMF.tex
pdflatex 01_Main_Manuscript_IJNMF.tex
```

当前源文件已独立编译成功，共 19 页，无未解析引用或文献。

## 其他必需文件核对

- Graphical Abstract Image 沿用原文件，未修改。
- Graphical Abstract Text 与最终主稿标题和作者一致，正文为 66 words、2 sentences，符合不超过 80 words 或 3 sentences 的要求。
- Author's Novelty File 与最终主稿的主要贡献一致，采用条目式说明，未重复粘贴摘要。

## 正文末尾声明

- 保留 **Conflict of Interest Statement**。
- 保留 **Author Contributions**，并使用 CRediT 角色表述；投稿系统中仍需逐位填写作者贡献。
- 保留 **Data Availability Statement**。
- 未擅自增加 Funding Information；如实际存在基金资助，请在投稿前补充基金名称和编号。

## 提交前人工确认

- 确认 Jianjun Chen 为通讯作者，邮箱为 `chenjj@zju.edu.cn`。
- 确认作者贡献分工已获得全部作者认可。
- 确认数据确实可由通讯作者在合理请求下提供。
- 如存在基金资助，确保主稿与投稿系统中的信息完全一致。

旧版主稿 PDF 已移动到 `source/archive_previous`，仅用于留档，不要上传。
