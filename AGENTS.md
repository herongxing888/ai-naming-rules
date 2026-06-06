# 文件命名规范（File Naming Convention）

> 本文件是给 AI 编码工具（Claude Code / Codex 等）读取的总则。
> **每次新建或重命名文件时，都必须遵守以下命名规范。**

## 一、代码文件

- 文件名一律 **kebab-case**：全小写，单词之间用连字符 `-` 连接。
  - ✅ `user-login-helper.ts`、`data-fetcher.py`
  - ❌ `UserLoginHelper.ts`、`user_login_helper.ts`、`userLoginHelper.ts`
- 文件名要说明「做什么」，用「名词」或「动词 + 名词」，具体而简洁。
- 测试文件与被测文件**同名**，加 `.test` 后缀：
  - ✅ `user-login-helper.ts` → `user-login-helper.test.ts`
- **禁止**在文件名里写日期、版本号或这类后缀：`v2`、`final`、`(1)`、`copy`。版本一律交给 Git 管理。
- 文件夹同样全小写 + 连字符。
- 例外：框架强制要求的写法按框架惯例（如 React 组件文件用大驼峰 `MyButton.tsx`）。

## 二、文档 / 资料文件（.md / 图片 / 表格 / 导出文件等）

- 重要文档带**日期前缀**，格式 `YYYY-MM-DD-描述`：
  - ✅ `2026-06-06-竞品调研报告.md`
- 名字要具体，避免笼统：
  - ✅ `q3-财务报告.xlsx`　❌ `报告.xlsx`
- 截图 / 素材用「对象 - 用途」：
  - ✅ `homepage-login.png`、`dashboard-overview.png`
- **禁止**版本号 / `final` / `(1)` / 下载留下的垃圾后缀；下载来的文件先改成规范名再入库。
- 文件夹：全小写 + 连字符；需要排序时加数字前缀，如 `01-current`、`02-archive`。

## 三、通用原则

- 不用空格，统一用连字符 `-`。
- 名字要能「自解释」——看文件名就知道里面是什么。
- 新建文件前先自问两件事：① 放对文件夹了吗？② 名字符合上面规范吗？
