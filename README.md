# ai-naming-rules

让 **Claude Code / Codex** 等 AI 工具在新建、保存、导出文件时，自动遵守一套统一的「文件命名与存放规范」。
配好之后，AI 不会再随手起 `报告.md`、`final(1).xlsx` 这种乱名字，文件也不会到处乱放。

> 这是一个**技能（Skill）**：一份写给 AI 看的「做事说明书」。AI 在要保存文件时，会自动拿出来照着做。

---

## 📦 仓库里有什么

| 路径 | 是什么 |
|---|---|
| `skills/file-naming-convention/SKILL.md` | 技能本体，规范全文都在这里 |
| `.claude-plugin/` | 插件配置，让 Claude Code 能用命令一键安装 |
| `README.md` | 本说明 |

---

## 📖 规范速览

**1. 两个区，各放各的**

```
<项目根目录>/
├── 交付文档/        # 给人看的成品，中文命名
└── _archive/        # 过程文件，全英文命名
    ├── records/     # 过程稿、记录、参考资料
    ├── logs/        # 运行日志
    └── env/         # AI 运行环境、脚本、中间数据
```

**2. 交付文档（Excel / Word / Markdown / PPT / PDF 等）**：`日期-任务简称-文件内容-版本号`

- 例：`20260623-押金留存-留存趋势分析-V1.0.xlsx`
- 日期 8 位不加符号；四段之间用半角 `-` 连接。

**3. 非交付文件（代码、配置、日志、中间数据）**：全英文、小写，用 `-` 或 `_`，不含中文和空格

- 例：`retention-analysis.py`、`run-20260623.log`

**4. 版本号**：从 `V1.0` 开始；小修小补 +0.1，大改或结论变化升主版本（`V1.x → V2.0`）；旧版本原地保留，新旧并存。

完整规则见 [`skills/file-naming-convention/SKILL.md`](skills/file-naming-convention/SKILL.md)。

---

## 🛠️ 安装（三种方式选一种，不要重复装）

### 方式 A：Claude Code 一键安装（推荐）

打开终端（Windows 按 `Win` 键搜「PowerShell」打开），依次输入下面两条命令，每条输完按回车：

```bash
claude plugin marketplace add herongxing888/ai-naming-rules
claude plugin install file-naming-convention@ai-naming-rules
```

- 第一条：告诉 Claude Code 去哪里找这个插件。
- 第二条：安装插件，所有项目都生效。

装完**关掉 Claude Code 再重新打开**即可。

### 方式 B：Claude Code 手动复制

1. 在本仓库页面点绿色 **「Code」** 按钮 → **「Download ZIP」**，下载后解压。
2. 把解压出来的 `skills/file-naming-convention` **整个文件夹**复制到：
   `C:\Users\你的用户名\.claude\skills\`
   （Mac / Linux 是 `~/.claude/skills/`；`.claude` 文件夹默认隐藏，需要先打开「显示隐藏的项目」。）
3. 重新打开 Claude Code。

### 方式 C：Codex

同方式 B，只是把文件夹复制到：
`C:\Users\你的用户名\.codex\skills\`（Mac / Linux 是 `~/.codex/skills/`）。

---

## 💡 可选：让它每次都生效

技能是 AI「觉得用得上」时才拿出来的。想让它**每次保存文件都必用**，可以在全局总则文件末尾加一段：

- Claude Code：`C:\Users\你的用户名\.claude\CLAUDE.md`
- Codex：`C:\Users\你的用户名\.codex\AGENTS.md`

```markdown
## 文件命名与存放（始终生效）
- 完成任务需要新建/保存/导出文件或文件夹时，必须遵守命名规范技能：`file-naming-convention`。
- 核心：交付文档放 `交付文档/`、中文名、格式 `日期-任务简称-文件内容-版本号`；代码/日志/AI 环境等非交付文件放 `_archive/`、全英文名。
```

文件不存在就新建一个；已经存在就把这段加到末尾，不要删掉原来的内容。

---

## ✅ 验证是否生效

打开 Claude Code 或 Codex，说一句：

> 「帮我把这次的分析结果整理成一份 Excel 报告。」

生效的话，文件会出现在 `交付文档/` 里，名字类似 `20261130-用户分析-分析报告-V1.0.xlsx`。

---

## 🕘 更新记录

| 版本 | 日期 | 变化 |
|---|---|---|
| V2.0 | 2026-11-30 | 改为技能格式，支持一键安装；规则改为「交付文档中文命名 + 版本号、过程文件英文命名」 |
| V1.0 | 2026-06-06 | 第一版：放进 CLAUDE.md / AGENTS.md 的总则（代码用短横线命名、禁止版本号）。已被 V2.0 取代，可在提交历史里找回 |

---

## ⚠️ 小提示

这是「软约束」：AI 会尽力遵守，绝大多数情况没问题，但不是 100% 强制。偶尔不规范时，提醒它一句即可。
