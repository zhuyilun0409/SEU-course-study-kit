# Course Study Kit

一个面向任意课程的 Codex Skill：从课件、讲义、作业、往年题、课堂笔记与授权字幕中提炼知识体系，并生成可配置的复习资料、题库、测验和模拟试卷。

## 能做什么

- 整理 PDF、DOCX、PPTX、Markdown、文本、JSON、CSV 等混合资料
- 区分课程权威资料、作业、往年题和辅助笔记，并记录来源覆盖情况
- 提炼知识点、易错点、常考方法、术语、公式与课程重点
- 按课程特点生成选择、判断、填空、简答、论述、计算、证明、编程、翻译、案例分析等题型
- 根据 JSON 蓝图自由配置题型、数量、分值、难度和试卷套数
- 复用作业或往年原题，并按要求明确标注
- 自动核对题量、总分、题号和答案覆盖，减少人工漏项
- 在用户有合法访问权限时，使用本地请求模板批量获取字幕；平台地址和凭据不会写进 Skill

它不会假设所有课程都采用同一种考试结构。软件工程可以是选择题、判断题和简答题；高等数学可以以计算和证明为主；程序设计课程可以生成代码阅读与编程题；语言课程也可以采用翻译、听力或写作题。

## 安装

将整个 `course-study-kit` 文件夹复制到：

```text
~/.codex/skills/course-study-kit
```

重启或刷新 Codex 后，可以这样提出任务：

```text
使用 $course-study-kit 分析这个课程文件夹，先推断考试结构，再生成复习提纲和两套模拟试卷。
```

```text
使用 $course-study-kit。考试包含 8 道计算题和 2 道证明题，总分 100；请基于课件和作业出三套卷。
```

## 推荐工作流

1. 提供课程资料所在文件夹，以及已知的考试通知或题型要求。
2. Codex 先盘点资料，并说明缺失项和考试结构依据。
3. 用 `assets/exam-config.example.json` 生成课程专属蓝图。
4. 生成知识点、题目、答案和评分点。
5. 使用内置校验脚本检查每套试卷。

默认建议产物包括学习指南、考试蓝图、试卷、答案与来源覆盖报告。具体文件数量以用户要求为准。

## 工具

```text
python scripts/build_corpus.py <课程资料目录> --output <语料目录>
```

整理受支持的课程文件，输出 `corpus.txt` 和 `manifest.json`。PDF 提取需要系统中存在 `pdftotext`；DOCX 和 PPTX 不需要 Office。

```text
python scripts/validate_exam.py --exam exam.md --config exam-config.json --answers answer-key.json
```

根据试卷中的 `<!-- exam-section:... -->` 标记检查题目数量、总分、题号和答案。

```text
python scripts/fetch_transcripts.py --ids-file ids.txt --url-template "https://example.edu/api/transcript/{id}" --request-template copied-request.txt --output transcript-output
```

字幕工具只应访问你被授权使用的平台。先加 `--dry-run` 可验证配置而不发出请求。请求模板含有敏感登录信息，不应提交到版本库，也不应分享给他人。

## 目录结构

```text
course-study-kit/
├── SKILL.md                 # Codex 工作指令
├── agents/openai.yaml       # 展示元数据
├── assets/                  # 配置与文档模板
├── references/              # 题型、质量与安全规则
└── scripts/                 # 语料、字幕与试卷校验工具
```

## 隐私与安全

- 只发布这个 Skill 文件夹，不要发布包含真实课程资料的上级目录。
- 不要提交 Cookie、JWT、请求导出、学生信息、受版权保护的课件或完整字幕。
- `.gitignore` 只能降低误提交风险，不能替代提交前检查。
- 已经公开过的会话令牌应立即失效或重新登录刷新。

## GitHub 开源说明

本目录按“代码与通用方法公开、课程内容和凭据不公开”的边界设计，可以作为独立仓库发布。发布前仍应：

1. 选择并添加开源许可证（如 MIT 或 Apache-2.0）；
2. 检查提交历史中没有课程文件、字幕、请求模板和身份信息；
3. 确认引用的第三方工具及样例内容符合其许可证；
4. 用秘密扫描工具再检查一次令牌与 Cookie。

没有许可证的公开 GitHub 仓库只能“公开查看”，不等于允许他人开源复用。

## 局限

- 扫描版 PDF 需要额外 OCR。
- 自动提取无法完全恢复复杂公式、图表、音频和实验操作，必要时应人工复核。
- 题目是否贴合真实考试仍取决于课程资料完整度和考试通知的准确性。

