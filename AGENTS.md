# AGENTS.md

This file provides guidance to Codex (Codex.ai/code) when working with code in this repository.

## 项目概述

Dan 的个人博客，Hugo + PaperMod 主题，部署到 GitHub Pages（`https://jst-well-dan.github.io/`）。用途：知识外化

## 内容来源

- 非金融类创作原稿的唯一事实来源是 Obsidian：`E:\OneDrive\Dan's NoteBook with Obsidian\Dan's Knowledge Base\70_创作\`。
- `content/posts/` 是选择性发布产物，不要直接手改已发布正文后反向维护原稿；发布或更新文章使用 `E:\OneDrive\Dan's NoteBook with Obsidian\Dan's Knowledge Base\.pi\skills\blog-publish\SKILL.md` 从 Obsidian 导出。
- `Writing/2_宏观内参`、`Writing/1_蹊涯写作` 和金融 vault 不纳入本发布流程；`Draft/` 为历史遗留目录，不再作为默认源稿。

## 常用命令

```bash
# 本地开发预览（含草稿）
hugo server -D

# 生产构建
hugo --gc --minify

# 新建文章（使用 archetype 模板）
hugo new posts/<slug>/index.md
```

## 仓库结构

```
content/posts/YYYY-MM-DD-<slug>/   每篇文章是独立的 Page Bundle
  index.md                        文章正文 + YAML front matter
  cover-*.png                     封面图，与 index.md 同目录（由 front matter 的 cover.image 引用）
  image-*.png                     正文图片，与 index.md 同目录（相对路径引用）
Obsidian .pi/skills/blog-publish/  从 Obsidian 原稿导出到博客（不在本仓库）
.agents/skills/oss-tools/        OSS 图片上传工具（保留）
```

> 目录名必须带 `YYYY-MM-DD-` 日期前缀，日期取 front matter 的 `date`，方便按时间排序。
> 非金融创作原稿放 Obsidian `70_创作/`；`Draft/` 已 gitignore，不再作为默认源稿。
> `dans-cover`、`dans-illustrate` 已移到 Obsidian vault 的 `.pi/skills/`。

## 文章规范

> 以下为博客发布产物 `content/posts/.../index.md` 的规范；Obsidian 创作原稿的 front matter 规范见 vault 的 `AGENTS.md`。

**Front matter 必填字段：**
```yaml
---
title: "文章标题"
date: 2026-01-01
description: "一句话摘要"
categories: ["工具与技术"]   # 三选一：AI与学习 / 金融与投资 / 工具与技术
tags: ["标签1", "标签2"]
cover:
  image: "cover-xxx.png"     # 必须对象格式；文件名与同目录封面图一致
---
```

**图片引用：** 使用相对路径 `![](image-name.png)`，图片文件放在同一 Page Bundle 目录下。不要使用 Obsidian 的 `![[image.png]]` 语法。

**封面图：** 每篇文章的封面统一通过 front matter 的 `cover.image` 指定，封面图由用户提供（暖琥珀品牌色系），文件放同目录。不要在正文里再重复写一遍 `![](cover-xxx.png)`。

## 品牌样式

"Gallery 逻辑"：PaperMod 主题保持中性灰，品牌色仅施加于链接和代码块左边框，使封面图的品牌色更突出。

- 亮色模式链接色：`#b45309`（暖琥珀）
- 暗色模式链接色：`#f97316`（明橙）
- 扩展主题样式只在 `static/css/dan-brand.css` 中修改，不动主题源码。

## 忽略文件

`Draft/`、`public/`、`resources/_gen/`、`.env`、`__pycache__/` 已被 `.gitignore` 忽略，不要提交。

## 部署

push 到 `main` 分支后，GitHub Actions 自动构建并部署。工作流使用 Hugo Extended v0.146.0，checkout 时递归拉取 submodule。

Pages 设置：仓库 Settings → Pages → Source 选 **GitHub Actions**。
