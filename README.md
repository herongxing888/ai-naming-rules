# file-naming-convention

让 **Claude Code / Codex / ChatGPT** 在新建、保存、导出文件时，自动遵守一套统一的「文件命名与存放规范」。
配好之后，AI 不会再随手起 `报告.md`、`final(1).xlsx` 这种乱名字，文件也不会到处乱放。

> 这是一个**技能（Skill）**：一份写给 AI 看的「做事说明书」。AI 要保存文件时，会自动拿出来照着做。
> 技能格式遵循通用的 [Agent Skills 开放标准](https://agentskills.io/specification)，Claude、Codex、ChatGPT 都能读。

---

## 📦 仓库里有什么

| 路径 | 是什么 |
|---|---|
| `skills/file-naming-convention/SKILL.md` | 技能本体，规范全文都在这里 |
| `skills/file-naming-convention/agents/openai.yaml` | ChatGPT / Codex 界面上显示的中文名和简介 |
| `.claude-plugin/` | 插件配置，Claude Code 和 Codex 都能用命令一键安装 |
| `scripts/build-chatgpt-zip.py` | 打包「上传到 ChatGPT 用的 zip」的小脚本 |
| [Releases 里的 zip](https://github.com/herongxing888/file-naming-convention/releases/latest) | 打包好的技能，直接下载上传到 ChatGPT |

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

**5. 在 ChatGPT 里**：没有本地文件夹时，下载文件照样按第 2 条命名；一次给多个文件就打包成 `日期-任务简称-交付包-版本号.zip`。

完整规则见 [`skills/file-naming-convention/SKILL.md`](skills/file-naming-convention/SKILL.md)。

---

## 🛠️ 安装（按你用的工具选一种，不要重复装）

> 下面说的「终端」：Windows 按 `Win` 键，搜「PowerShell」打开；输入命令后按回车执行。

### Claude Code：一键安装（推荐）

在终端依次输入两条命令：

```bash
claude plugin marketplace add herongxing888/file-naming-convention
claude plugin install file-naming-convention@file-naming-convention
```

- 第一条：告诉 Claude Code 去哪里找这个插件。
- 第二条：安装插件，所有项目都生效。

装完**关掉 Claude Code 再重新打开**即可。

### ChatGPT：上传 zip

1. 下载打包好的技能：[file-naming-convention.zip](https://github.com/herongxing888/file-naming-convention/releases/latest/download/file-naming-convention.zip)（**不用解压**）。
2. 打开 ChatGPT，在左侧栏点 **「插件（Plugins）」** → 切到 **「技能（Skills）」** 标签。
3. 点 **「添加（Add）」** → **「从电脑上传（Upload from your computer）」**，选第 1 步下载的 zip。
4. ChatGPT 会先做安全扫描，扫描通过后技能就能用了。对话里输入 `@` 可以手动点名这个技能。

> ⚠️ **哪些账号能用**：按 [OpenAI 帮助中心](https://help.openai.com/articles/20001066)的说明，上传技能目前面向 ChatGPT **Business、Enterprise、Healthcare、Edu** 账号（还要看管理员是否开放了上传）；独立技能在 **ChatGPT 桌面应用**里使用。个人账号如果找不到「技能」入口，说明暂时还不支持。

### Codex：一键安装

在终端依次输入：

```bash
codex plugin marketplace add herongxing888/file-naming-convention
codex plugin add file-naming-convention@file-naming-convention
```

### 手动复制（Claude Code / Codex 都适用）

1. 在本仓库页面点绿色 **「Code」** 按钮 → **「Download ZIP」**，下载后解压。
2. 把解压出来的 `skills/file-naming-convention` **整个文件夹**复制到：
   - Claude Code：`C:\Users\你的用户名\.claude\skills\`
   - Codex：`C:\Users\你的用户名\.codex\skills\`

   （Mac / Linux 把 `C:\Users\你的用户名\` 换成 `~/`；`.claude`、`.codex` 文件夹默认隐藏，需要先打开「显示隐藏的项目」。）
3. 重新打开 Claude Code 或 Codex。

---

## 💡 可选：让它每次都生效（Claude Code / Codex）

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

在 Claude Code、Codex 或 ChatGPT 里说一句：

> 「帮我把这次的分析结果整理成一份 Excel 报告。」

生效的话，文件名会类似 `20261130-用户分析-分析报告-V1.0.xlsx`；Claude Code / Codex 还会把它放进 `交付文档/`。

---

## 🔧 维护：改了技能之后怎么更新 ChatGPT 的 zip

ChatGPT 用的是 Releases 里的 zip，改完 `SKILL.md` 后要重新打包并发一个新版本：

```bash
python scripts/build-chatgpt-zip.py
gh release create v<新版本号> dist/file-naming-convention.zip --title "v<新版本号>" --notes "更新说明"
```

Claude Code / Codex 的一键安装直接读仓库内容，不需要这一步。

---

## 🕘 更新记录

| 版本 | 日期 | 变化 |
|---|---|---|
| V2.1 | 2026-11-30 | 兼容 ChatGPT：新增 ChatGPT 上传用 zip、界面中文名（`agents/openai.yaml`）、「没有本地文件夹时」的规则；新增 Codex 一键安装；仓库由 `ai-naming-rules` 改名为 `file-naming-convention`（旧地址自动跳转） |
| V2.0 | 2026-11-30 | 改为技能格式，支持 Claude Code 一键安装；规则改为「交付文档中文命名 + 版本号、过程文件英文命名」 |
| V1.0 | 2026-06-06 | 第一版：放进 CLAUDE.md / AGENTS.md 的总则（代码用短横线命名、禁止版本号）。已被取代，可在提交历史里找回 |

---

## ⚠️ 小提示

这是「软约束」：AI 会尽力遵守，绝大多数情况没问题，但不是 100% 强制。偶尔不规范时，提醒它一句即可。
