# 学术论文图片收集站

一个无框架、离线可用的静态站点，按推文展示顺序收录 10 张论文图，并保留论文原文 Fig. 编号、研究主题与 DOI 溯源链接。

## 打开方式

直接用浏览器打开 `index.html`。图片、元数据 CSS 和 JavaScript 都在本地目录；页面不使用 `fetch()`、npm 依赖或外部网络请求。

## 功能

- 图片卡片网格展示 10 张收录图；
- 每张卡片标注：推文顺序号（第 N 张）、论文原文 Fig. 编号、研究主题、标题、DOI；
- 按标题、主题、DOI、Fig. 编号关键词搜索；
- 按研究主题筛选；
- DOI 链接跳转 `doi.org`，用于核对论文原图与上下文。

## 目录

```text
paper-figures-site/
├── index.html
├── style.css
├── app.js
├── data/
│   ├── figures.json
│   └── figures-data.js
├── images/
│   ├── fig-01.png … fig-10.png
├── reports/
│   └── site-preview.png
└── tools/
    └── check_site.py
```

## 验证

```bash
python3 tools/check_site.py
```

检查项包括：10 条记录顺序编号完整、图片文件存在且非空、内嵌元数据与 JSON 一致、HTML 引用资源存在、DOM 节点 ID 匹配、JavaScript 语法通过。

## 版权说明

图片仅用于个人研究归档；论文与图片版权归原作者及出版方所有。站点不复制论文正文，只保存缩略图元数据和 DOI 溯源链接。
