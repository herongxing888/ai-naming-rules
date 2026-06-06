# ai-naming-rules

让 **Claude Code / Codex** 等 AI 编码工具在生成文件时，自动遵守一套统一的「文件命名规范」。
配好之后，AI 就不会再随手起名 `报告.md`、`report-final(1).js` 这种乱名字了。

---

## 📦 这个仓库里有什么

| 文件 | 给谁读 |
|---|---|
| `CLAUDE.md` | Claude Code 自动读取 |
| `AGENTS.md` | Codex 自动读取 |

> 两个文件内容**完全一样**，只是不同工具读不同的文件名。

---

## ⬇️ 第一步：把仓库下载到新电脑

**方法一（最简单，不用敲命令，推荐）**
1. 打开本仓库的 GitHub 页面；
2. 点绿色的 **「Code」** 按钮 → **「Download ZIP」**；
3. 把下载的压缩包**解压**出来，得到 `CLAUDE.md`、`AGENTS.md` 两个文件。

**方法二（会用命令行的话）**
```bash
git clone https://github.com/herongxing888/ai-naming-rules.git
```

---

## 🛠️ 第二步：安装（二选一）

### 安装方式 A：全局生效（推荐，所有项目都自动套用）

把内容放进这两个「总则文件」里。以 **Windows** 为例（把 `你的用户名` 换成你电脑的用户名）：

| 把这个文件的内容 | 放到这里 |
|---|---|
| `CLAUDE.md` | `C:\Users\你的用户名\.claude\CLAUDE.md` |
| `AGENTS.md` | `C:\Users\你的用户名\.codex\AGENTS.md` |

- 如果目标文件**已经存在**：把内容**追加到文件末尾**（不要删掉原来的内容）。
- 如果目标文件**不存在**：直接把本仓库的文件复制过去、改成对应名字即可。

> Mac / Linux 对应路径是 `~/.claude/CLAUDE.md` 和 `~/.codex/AGENTS.md`。

### 安装方式 B：只给某一个项目生效

把 `CLAUDE.md` 和 `AGENTS.md` 两个文件，直接**复制到那个项目的根目录**（和项目代码放一起）即可。

---

## ✅ 第三步：验证是否生效

打开 Claude 或 Codex，让它新建一个文件，比如说：

> 「帮我新建一个处理用户登录的工具文件」

如果规范生效了，它会命名成 `user-login-helper.ts` 这种规范名，
而**不是** `UserLoginHelper.ts` 或 `用户登录.ts`。

---

## 📖 规范长什么样（速览）

- **代码文件**：全小写 + 连字符（kebab-case），如 `user-login-helper.ts`；测试文件加 `.test`；禁止日期/版本号/`final`/`(1)`。
- **文档/图片**：重要文档带日期前缀 `YYYY-MM-DD-描述.md`；截图用「对象-用途」如 `homepage-login.png`。
- **通用**：不用空格、名字能自解释、文件夹也全小写加连字符。

完整规则见 `CLAUDE.md`。

---

## ⚠️ 小提示

这是「软约束」——AI 会尽力遵守，绝大多数情况没问题，但不是 100% 强制。偶尔不规范时，提醒它一句即可。
