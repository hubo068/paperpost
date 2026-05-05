# PaperPost

PaperPost 是一个 Codex skill，用于把学术论文、摘要、图表、截图或论文笔记生成信息密度较高的一页式学术海报。它适用于 `论文海报`、`学术海报`、会议海报、中文/英文双语海报，以及论文可视化摘要海报等任务。

![PaperPost 示例海报](paperpost_output/machine_learning_teaching_reform_poster.png)

## 仓库内容

- `skills/paperpost/SKILL.md`：PaperPost skill 的核心说明文件。
- `skills/paperpost/agents/openai.yaml`：skill 在 Codex 界面中的展示元数据。
- `generate_paperpost_poster.py`：一个示例海报生成脚本，基于机器学习课程教学改革论文生成英文海报。
- `paperpost_output/`：示例脚本生成的 PNG、PDF 和 HTML 海报文件。

## 安装 Skill

### Windows PowerShell

```powershell
git clone https://github.com/hubo068/paperpost.git
cd paperpost

$skillRoot = if ($env:CODEX_HOME) {
  Join-Path $env:CODEX_HOME "skills"
} else {
  Join-Path $env:USERPROFILE ".codex\skills"
}

New-Item -ItemType Directory -Force -Path $skillRoot | Out-Null
Copy-Item -Recurse -Force -LiteralPath ".\skills\paperpost" -Destination $skillRoot
```

复制完成后，skill 通常位于：

```text
%USERPROFILE%\.codex\skills\paperpost
```

如果设置了 `CODEX_HOME`，则位于：

```text
%CODEX_HOME%\skills\paperpost
```

### macOS / Linux

```bash
git clone https://github.com/hubo068/paperpost.git
cd paperpost

SKILL_ROOT="${CODEX_HOME:-$HOME/.codex}/skills"
mkdir -p "$SKILL_ROOT"
cp -R skills/paperpost "$SKILL_ROOT/"
```

安装后，重新开启一个 Codex 会话，或在对话中显式使用 `$paperpost` 触发该 skill。

## 验证安装

如果本地包含 Codex 自带的 skill 校验脚本，可以运行：

```powershell
$skillRoot = if ($env:CODEX_HOME) {
  Join-Path $env:CODEX_HOME "skills"
} else {
  Join-Path $env:USERPROFILE ".codex\skills"
}

$validator = Join-Path $env:USERPROFILE ".codex\skills\.system\skill-creator\scripts\quick_validate.py"
python -X utf8 $validator (Join-Path $skillRoot "paperpost")
```

期望输出：

```text
Skill is valid!
```

## 使用方式

在 Codex 中直接点名调用 skill：

```text
Use $paperpost to generate a one-page academic poster from this PDF.
```

常见示例：

```text
Use $paperpost to turn paper.pdf into an English academic poster.
```

```text
Use $paperpost to create a bilingual Chinese-English poster from this abstract and these figures.
```

```text
Use $paperpost to summarize this paper as a portrait research poster with method, case, findings, and keywords.
```

也可以用中文描述任务，例如：

```text
请用 $paperpost 把这篇论文生成一页英文论文海报。
```

```text
请用 $paperpost 根据摘要、关键词和图表生成中文学术海报。
```

## PaperPost 会做什么

PaperPost 会引导 Codex 完成以下工作：

- 抽取论文标题、作者、单位、发表信息、关键词、DOI、ORCID 或 URL 等元数据；
- 提炼论文的中心论点，而不是直接复制摘要；
- 将论文内容转换为海报模块，例如问题背景、研究框架、方法流程、案例剖面、贡献卡片和结论；
- 构建概念图、流程图、架构图、方法面板或编号发现卡片；
- 保留论文中的关键数字和证据，并标注其语境；
- 避免伪造缺失的 DOI、期刊/会议、样本量、指标或发表日期；
- 检查最终海报是否层级清晰、文字不重叠、信息可追溯。

## 示例海报脚本

本仓库包含一个示例脚本：

```powershell
python generate_paperpost_poster.py
```

运行后会重新生成：

- `paperpost_output/machine_learning_teaching_reform_poster.png`
- `paperpost_output/machine_learning_teaching_reform_poster.pdf`
- `paperpost_output/machine_learning_teaching_reform_poster.html`

示例脚本依赖 Python 和 Pillow。普通 Python 环境可通过以下命令安装 Pillow：

```bash
pip install pillow
```

示例脚本目前使用 Windows 字体路径，例如 `C:/Windows/Fonts/...`。如果在 macOS 或 Linux 上运行，请将 `generate_paperpost_poster.py` 中的 `FONT_*` 常量改为本机字体文件路径。

## 注意事项

- PaperPost skill 本身不依赖示例脚本；示例脚本只是展示生成效果。
- `paperpost_output/` 中的海报文件是参考产物，可以用来了解推荐的视觉密度和结构。
- 如果原始论文缺少发表信息、DOI 或其他元数据，PaperPost 应标记为缺失，而不是自行编造。
