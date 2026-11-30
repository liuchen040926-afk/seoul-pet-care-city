# SEOUL PET CARE CITY — Symbol Atlas

这是韩语交互信息设计网站。默认综合图，另有登记犬、动物医院和每千犬医院三个独立模式。保留25区真实数据、真实地图、来源、排序、比较、搜索和下载。

## 本地运行

安装 Node.js 24 后，在项目目录执行：

```bash
npm install
npm run dev
```

打开终端显示的网址，通常是 `http://localhost:5173/`。无需账号、数据库或API密钥。

构建：`npm run build`，发布文件在 `dist/`。检查：`npm test`、`npm run test:ui`、`npm run test:pages`。可选浏览器测试需要Python Playwright与Chromium：`python scripts/test-symbol-atlas.py`，默认测试5176端口，也可设置TEST_URL。

## 直接打开

`exports/SEOUL_PET_CARE_CITY_REDESIGN.html` 为完整离线单文件，可在浏览器打开。生成命令 `npm run build:standalone`。包含数据、字体、地图和官方PDF。课堂演示不依赖实时接口。

## 三个综合原型

在网站地址后加：`?concept=radial`（最终案）、`?concept=bloom`、`?concept=constellation`。三个原型使用同一份真实数据与不同构图。四模式参数：`?mode=combined`、`?mode=registered_dogs`、`?mode=veterinary_hospitals`、`?mode=hospitals_per_1000_dogs`。

## 文件

- `src/exhibition/ModeChart.jsx`：三种综合构图、原创符号与四模式图形
- `src/exhibition/symbols.mjs`：爪印、医疗节点和花瓣几何
- `data/processed/`：未改动的CSV、JSON、GeoJSON
- `data/raw/report-2024/`：官方原件、图表和转录表
- `data/raw/recheck-20261201/`：重新下载的官方PDF及一致性证明
- `docs/SYMBOL_ATLAS_DESIGN.md`：参考分析、9项方案比较、三轮深化
- `docs/DATA_AUDIT_20261201.md`：本次数据复核
- `TEST_REPORT.md`：本次实际测试与限制
- `exports/symbol-atlas/`：三方案、四模式截图和实际海报导出
- `/review/`：浏览器查看设计比较与下载文件

原始图表数字均来自2024年3月口径的官方报告。累计登记包含死亡个体；医院数是历史报告汇总。数据定义不能理解成当前存活犬数或医疗质量。

## GitHub Pages

构建采用相对路径，兼容 `/seoul-pet-care-city/`。GitHub仓库使用 `.github/workflows/deploy-pages.yml` 中的自动构建工作流（实际文件名可能不同），推送main后自动发布。Pages应选择 GitHub Actions。本地静态发布只需上传dist内容。

项目保留SIL开放字体许可。字体已经本地保存，不依赖在线字体。重新生成字体子集是开发可选步骤；需要通过SEOUL_FONT_SOURCE指定完整原字体目录，普通运行不需要执行。
