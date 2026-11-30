# Paper Deep Reader

**简体中文** | [English](README.en.md)

> 一个面向学术论文精读与汇报的双轨 Skill：分别处理研究型论文与综述型论文，通过三遍阅读生成带 PDF 页码证据的结构化精读卡，并可进一步派生汇报提纲与演讲稿。

## 项目简介

现有论文阅读模板往往把研究型论文和综述型论文混在一起：前者需要重点审查问题、创新、方法与实验证据，后者则需要重点还原分类体系、代表路线、文献覆盖与开放问题。

**Paper Deep Reader** 将两类论文拆分为独立阅读轨道，在完整阅读论文的基础上回答对应的 15 个核心问题。它强调“论文原文—读者推断—外部资料”的证据边界，避免把个人评价写成作者结论，也避免把旧综述中的研究空白直接当作当前空白。

本项目面向支持 `SKILL.md` 规范的 Agent 环境，可用于：

- 论文精读与文献阅读笔记；
- 研究方法、创新点和实验证据链分析；
- 综述分类体系、代表路线与文献地图拆解；
- 论文局限性与批判性阅读；
- 课程汇报、组会汇报提纲和演讲稿准备；
- 将论文方法与个人研究方向建立有依据的联系。

## 核心特性

### 1. 研究型与综述型双轨阅读

| 维度 | 研究型论文 | 综述型论文 |
|---|---|---|
| 核心对象 | 新问题、新方法、新模型、新数据集或新实验发现 | 已有研究的收集、分类、比较与评价 |
| 阅读主线 | 问题 → 困难 → 创新 → 方法 → 实验 → 局限 | 领域 → 分类 → 路线 → 比较 → 覆盖 → 开放问题 |
| 创新分析 | 区分已有技术、核心创新与辅助设计 | 区分分类框架创新与具体方法罗列 |
| 证据重点 | 数据划分、基线、指标、主结果、消融与统计波动 | 分类依据、类别关系、代表文献、检索与覆盖范围 |
| 汇报脉络 | 问题—困难—创新—证据—局限—启发 | 领域—分类—路线—比较—开放问题—近期进展 |

混合型论文会根据主要贡献和用户阅读目的选择轨道，必要时由用户指定优先框架。

### 2. 三遍阅读与 15 问框架

| 阅读深度 | 阅读范围 | 适用目标 |
|---|---|---|
| 第一遍：快速定位 | Q1–Q5 | 判断论文主题、研究问题、核心思想与阅读价值 |
| 第二遍：系统理解 | Q1–Q10 | 理解方法或分类体系，并初步评价可信度与研究价值 |
| 第三遍：深入精读 | Q1–Q15 | 审查公式、实验、消融、文献覆盖、局限和研究启发 |

用户只说“精读”时默认采用第三遍；只说“总结”时默认采用第一遍。论文未报告的信息应明确标注，而不是为了填满模板进行猜测。

### 3. 明确的证据边界

精读卡使用三类标记：

```text
【原文｜PDF第N页】  论文事实、实验数值和作者主张
【推断】             读者解释、评价、批判性判断和研究关联
【外部】             论文之外的资料，并附可核验来源
```

同时遵循以下约束：

- 页码按照实际读取的 PDF 页序记录，必要时补充论文印刷页码；
- 保留数据集划分、指标定义、实验条件和数值口径；
- 论文未提供的信息写“论文未报告”；
- 未实际查看图、表、公式或代码时，不声称已经完成相应分析；
- 区分作者承认的局限与读者推断的局限；
- 旧综述中的开放问题只有结合近期文献核实后，才能表述为当前仍成立。

## 项目结构

```text
paper-deep-reader/
├── SKILL.md
├── README.md
├── README.en.md
├── example.md             # 真实任务、量化基线、问题披露与推广场景
├── cycle-log.md           # 循环账本与下一版改进杠杆
├── assets/                # 报告流程图与真实终端记录的可视化
├── examples/              # 双轨精读卡、反例和原始终端日志
├── references/
│   ├── research-paper.md  # 研究型论文三遍阅读法与 15 问
│   ├── review-paper.md    # 综述型论文三遍阅读法与 15 问
│   ├── reading-card.md    # 七部分结构化精读卡模板
│   └── presentation.md    # 双轨汇报提纲与演讲稿派生规则
└── scripts/
    └── check_reading_card.py
```

`SKILL.md` 只保留核心工作流程；详细阅读框架按需加载，减少不必要的上下文占用。

## Quick Start

### 1. 克隆仓库并复现真实校验

```bash
git clone https://github.com/wcwen/paper-deep-reader.git
cd paper-deep-reader

python3 scripts/check_reading_card.py examples/misa_research_reading_card.md --type research --depth 3
python3 scripts/check_reading_card.py examples/mml_survey_reading_card.md --type review --depth 3
```

前两条命令均应输出 `PASS`。还可以运行故意缺少页码证据与推断标记的反例：

```bash
python3 scripts/check_reading_card.py examples/invalid_reading_card.md --type research --depth 3
```

该命令应输出两项 `ERROR`，以 `FAIL` 结束并返回退出码 `1`。三份原始终端输出保存在 [`examples/logs/`](examples/logs/) 中。

### 2. 在 Agent 中使用

本仓库以源码形式发布。将完整的 `paper-deep-reader` 目录导入支持本地 `SKILL.md` 的客户端，不要只复制 `SKILL.md` 而遗漏 `references/` 和 `scripts/`。具体导入入口、技能目录和自动触发行为以所用客户端为准，首次使用时应实际验证。

### 3. 查看课程实测材料

- [实战使用报告](example.md)
- [研究型论文精读卡](examples/misa_research_reading_card.md)
- [综述型论文精读卡](examples/mml_survey_reading_card.md)
- [循环账本](cycle-log.md)

## 使用方式

导入后，可以上传论文全文并使用类似指令：

```text
请精读这篇论文，先判断它属于研究型还是综述型，再按对应框架生成第三遍精读卡。
```

```text
请用研究型论文轨道阅读这篇文章，重点分析核心创新、实验证据和消融实验。
```

```text
请用综述型论文轨道拆解这篇文章的分类体系，比较各类技术路线，并说明文献覆盖边界。
```

```text
请根据这份精读卡生成课程汇报提纲和逐页演讲稿，保持数据、术语与结论一致。
```

如果只有标题或摘要，Skill 只应进行明确标注的初步阅读，不应假装完成全文精读。

## 精读卡结构

输出统一组织为七个部分：

1. 文献信息与阅读定位；
2. 第一遍阅读；
3. 第二遍阅读；
4. 第三遍阅读；
5. 局限与批判性阅读；
6. 研究启发与后续行动；
7. 证据与来源说明。

研究型与综述型轨道分别保留对应问题，不在同一份精读卡中机械并列两套模板。

## 自动校验

项目提供一个仅依赖 Python 标准库的检查脚本，用于检查精读卡的必备结构、论文类型、页码证据、原文与推断标记、轨道关键词和外部来源说明。

在技能目录下运行：

```bash
# 研究型论文，第三遍阅读
python3 scripts/check_reading_card.py <reading-card.md> --type research --depth 3

# 综述型论文，第三遍阅读
python3 scripts/check_reading_card.py <reading-card.md> --type review --depth 3
```

校验通过时输出：

```text
PASS
```

发现结构或证据标记问题时输出具体错误，以退出码 `1` 结束，并显示：

```text
FAIL
```

该脚本用于检查基本结构和证据规范，不能替代人工判断论文理解是否准确、实验解释是否合理或引用是否真正支持结论。

## 已完成的测试

| 测试对象 | 类型 | 结果 |
|---|---|---|
| Hazarika 等，*MISA: Modality-Invariant and -Specific Representations for Multimodal Sentiment Analysis* | 研究型论文 | 按第三遍流程生成精读卡，14 处页码证据，校验通过 |
| Baltrusaitis 等，*Multimodal Machine Learning: A Survey and Taxonomy* | 综述型论文 | 按第三遍流程生成精读卡，25 处页码证据，校验通过 |
| 刻意删除页码和推断标记的无效样例 | 反例测试 | 正确报告 2 项错误并以 `FAIL` 拦截 |
| 打包后的独立解包测试 | 技能包冒烟测试 | 两个正例通过，反例按预期拦截 |

此外，已检查 YAML frontmatter 字段、技能目录命名、Markdown 内部引用和压缩包完整性。测试脚本未运行论文作者代码，因此不把论文结果表述为本地复现结果。

## 上传到 GitHub

如果希望将技能目录本身作为仓库根目录，可在该目录中执行：

```bash
git init
git add .
git commit -m "Initial release of paper-deep-reader"
git branch -M main
git remote add origin https://github.com/<your-github-username>/paper-deep-reader.git
git push -u origin main
```

请先将 `<your-github-username>` 替换为自己的 GitHub 用户名，并确保远程仓库地址与实际仓库一致。若远程仓库已经包含提交，先检查远程内容，不要直接强制推送。

## 适用范围与限制

- 本项目是阅读流程与质量控制工具，不代替论文原文。
- 自动生成的事实、数值和页码仍应由使用者抽查。
- 近期研究进展和当前研究空白需要额外检索，不能仅由旧论文推出。
- 自动校验覆盖结构与证据标记，不等于学术同行评审。
- 已完成阅读流程与脚本测试；不同客户端的导入方式和自动触发行为需以实际环境为准。
